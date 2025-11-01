from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
from typing import List, Optional
import random
import string
from datetime import datetime, timedelta

from app.database import engine, get_db
from app import models, schemas

# Create database tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="訂單管理系統",
    description="Order Management System API",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


def generate_order_number():
    """Generate a unique order number"""
    prefix = "".join(random.choices(string.digits, k=3))
    suffix = "".join(random.choices(string.digits, k=7))
    return f"{prefix}-{suffix}"


@app.get("/")
async def root():
    return FileResponse("index.html")


@app.get("/api/health")
async def health_check():
    return {"status": "healthy"}


@app.post("/api/orders", response_model=schemas.Order, status_code=status.HTTP_201_CREATED)
async def create_order(order: schemas.OrderCreate, db: Session = Depends(get_db)):
    """創建新訂單"""
    # Calculate subtotal
    subtotal = sum(item.price * item.quantity for item in order.items)

    # Calculate total
    total = subtotal + order.shipping_fee + order.tax - order.discount

    # Create order
    db_order = models.Order(
        order_number=generate_order_number(),
        customer_name=order.customer_name,
        customer_address=order.customer_address,
        status=order.status,
        estimated_delivery=order.estimated_delivery or (datetime.utcnow() + timedelta(days=7)),
        subtotal=subtotal,
        shipping_fee=order.shipping_fee,
        tax=order.tax,
        discount=order.discount,
        total=total
    )

    db.add(db_order)
    db.commit()
    db.refresh(db_order)

    # Create order items
    for item in order.items:
        db_item = models.OrderItem(
            order_id=db_order.id,
            product_name=item.product_name,
            quantity=item.quantity,
            price=item.price,
            color=item.color,
            size=item.size,
            image_url=item.image_url
        )
        db.add(db_item)

    db.commit()
    db.refresh(db_order)

    return db_order


@app.get("/api/orders", response_model=schemas.OrderList)
async def list_orders(
    skip: int = 0,
    limit: int = 100,
    status: Optional[models.OrderStatus] = None,
    db: Session = Depends(get_db)
):
    """獲取訂單列表"""
    query = db.query(models.Order)

    if status:
        query = query.filter(models.Order.status == status)

    total = query.count()
    orders = query.order_by(models.Order.order_date.desc()).offset(skip).limit(limit).all()

    return {"orders": orders, "total": total}


@app.get("/api/orders/{order_id}", response_model=schemas.Order)
async def get_order(order_id: int, db: Session = Depends(get_db)):
    """獲取訂單詳情"""
    order = db.query(models.Order).filter(models.Order.id == order_id).first()

    if not order:
        raise HTTPException(status_code=404, detail="訂單不存在")

    return order


@app.get("/api/orders/number/{order_number}", response_model=schemas.Order)
async def get_order_by_number(order_number: str, db: Session = Depends(get_db)):
    """通過訂單號獲取訂單詳情"""
    order = db.query(models.Order).filter(models.Order.order_number == order_number).first()

    if not order:
        raise HTTPException(status_code=404, detail="訂單不存在")

    return order


@app.patch("/api/orders/{order_id}", response_model=schemas.Order)
async def update_order(
    order_id: int,
    order_update: schemas.OrderUpdate,
    db: Session = Depends(get_db)
):
    """更新訂單"""
    db_order = db.query(models.Order).filter(models.Order.id == order_id).first()

    if not db_order:
        raise HTTPException(status_code=404, detail="訂單不存在")

    update_data = order_update.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(db_order, field, value)

    # Recalculate total if financial fields are updated
    if any(field in update_data for field in ['shipping_fee', 'tax', 'discount']):
        db_order.total = db_order.subtotal + db_order.shipping_fee + db_order.tax - db_order.discount

    db.commit()
    db.refresh(db_order)

    return db_order


@app.delete("/api/orders/{order_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_order(order_id: int, db: Session = Depends(get_db)):
    """刪除訂單"""
    db_order = db.query(models.Order).filter(models.Order.id == order_id).first()

    if not db_order:
        raise HTTPException(status_code=404, detail="訂單不存在")

    db.delete(db_order)
    db.commit()

    return None


@app.get("/api/statistics")
async def get_statistics(db: Session = Depends(get_db)):
    """獲取訂單統計"""
    total_orders = db.query(models.Order).count()

    status_counts = {}
    for status in models.OrderStatus:
        count = db.query(models.Order).filter(models.Order.status == status).count()
        status_counts[status.value] = count

    total_revenue = db.query(models.Order).with_entities(
        db.func.sum(models.Order.total)
    ).scalar() or 0

    return {
        "total_orders": total_orders,
        "status_counts": status_counts,
        "total_revenue": float(total_revenue)
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

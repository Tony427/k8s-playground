from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime
from app.models import OrderStatus


class OrderItemBase(BaseModel):
    product_name: str
    quantity: int = Field(gt=0)
    price: float = Field(ge=0)
    color: Optional[str] = None
    size: Optional[str] = None
    image_url: Optional[str] = None


class OrderItemCreate(OrderItemBase):
    pass


class OrderItem(OrderItemBase):
    id: int
    order_id: int

    class Config:
        from_attributes = True


class OrderBase(BaseModel):
    customer_name: str
    customer_address: str
    status: OrderStatus = OrderStatus.PENDING
    estimated_delivery: Optional[datetime] = None
    shipping_fee: float = Field(default=0.0, ge=0)
    tax: float = Field(default=0.0, ge=0)
    discount: float = Field(default=0.0, ge=0)


class OrderCreate(OrderBase):
    items: List[OrderItemCreate]


class OrderUpdate(BaseModel):
    customer_name: Optional[str] = None
    customer_address: Optional[str] = None
    status: Optional[OrderStatus] = None
    estimated_delivery: Optional[datetime] = None
    shipping_fee: Optional[float] = None
    tax: Optional[float] = None
    discount: Optional[float] = None


class Order(OrderBase):
    id: int
    order_number: str
    order_date: datetime
    subtotal: float
    total: float
    items: List[OrderItem] = []

    class Config:
        from_attributes = True


class OrderList(BaseModel):
    orders: List[Order]
    total: int

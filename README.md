# 訂單管理系統 (Order Management System)

基於 FastAPI 和 PostgreSQL 17 的現代化訂單管理系統，具備完整的 Kubernetes 部署配置。

## 功能特點

- ✅ RESTful API 設計
- ✅ PostgreSQL 17 資料庫
- ✅ 深色模式 UI
- ✅ 響應式設計
- ✅ 訂單狀態追蹤
- ✅ 即時統計儀表板
- ✅ Kubernetes 原生部署
- ✅ 健康檢查與自動恢復

## 技術棧

- **後端**: FastAPI (Python 3.11)
- **資料庫**: PostgreSQL 17
- **容器化**: Docker
- **編排**: Kubernetes
- **ORM**: SQLAlchemy
- **前端**: HTML + Tailwind CSS + Vanilla JavaScript

## 專案結構

```
k8s/
├── app/
│   ├── __init__.py
│   ├── main.py           # FastAPI 主應用程式
│   ├── models.py         # 資料庫模型
│   ├── schemas.py        # Pydantic 模型
│   └── database.py       # 資料庫連接
├── k8s/
│   ├── namespace.yaml           # Kubernetes 命名空間
│   ├── postgres-secret.yaml     # PostgreSQL 密鑰
│   ├── postgres-pvc.yaml        # 持久化存儲聲明
│   ├── postgres-deployment.yaml # PostgreSQL 部署
│   ├── app-configmap.yaml       # 應用配置
│   └── app-deployment.yaml      # 應用部署
├── index.html           # 訂單列表頁面
├── order.html           # 訂單詳情頁面
├── Dockerfile           # Docker 映像構建文件
├── requirements.txt     # Python 依賴
├── init-db.sql         # 資料庫初始化腳本
└── README.md           # 本文件
```

## API 端點

### 訂單管理

- `POST /api/orders` - 創建新訂單
- `GET /api/orders` - 獲取訂單列表
- `GET /api/orders/{order_id}` - 獲取訂單詳情
- `GET /api/orders/number/{order_number}` - 通過訂單號獲取訂單
- `PATCH /api/orders/{order_id}` - 更新訂單
- `DELETE /api/orders/{order_id}` - 刪除訂單
- `GET /api/statistics` - 獲取統計數據
- `GET /api/health` - 健康檢查

## 快速開始

### 本地開發

1. **安裝依賴**

```bash
pip install -r requirements.txt
```

2. **啟動 PostgreSQL**

```bash
docker run -d \
  --name postgres \
  -e POSTGRES_USER=orderuser \
  -e POSTGRES_PASSWORD=orderpass \
  -e POSTGRES_DB=orderdb \
  -p 5432:5432 \
  postgres:17-alpine
```

3. **初始化資料庫**

```bash
psql -h localhost -U orderuser -d orderdb -f init-db.sql
```

4. **啟動應用**

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

5. **訪問應用**

- 主頁: http://localhost:8000
- API 文檔: http://localhost:8000/docs

### Docker 部署

1. **構建映像**

```bash
docker build -t order-management-api:latest .
```

2. **使用 Docker Compose 運行** (需要創建 docker-compose.yml)

```bash
docker-compose up -d
```

### Kubernetes 部署

1. **應用所有配置**

```bash
kubectl apply -f k8s/namespace.yaml
kubectl apply -f k8s/postgres-secret.yaml
kubectl apply -f k8s/postgres-pvc.yaml
kubectl apply -f k8s/postgres-deployment.yaml
kubectl apply -f k8s/app-configmap.yaml
kubectl apply -f k8s/app-deployment.yaml
```

2. **檢查部署狀態**

```bash
kubectl get pods -n order-system
kubectl get svc -n order-system
```

3. **獲取服務地址**

```bash
kubectl get svc order-api -n order-system
```

4. **初始化資料庫數據**

```bash
# 獲取 PostgreSQL Pod 名稱
POD_NAME=$(kubectl get pod -n order-system -l app=postgres -o jsonpath="{.items[0].metadata.name}")

# 複製 SQL 文件到 Pod
kubectl cp init-db.sql order-system/$POD_NAME:/tmp/init-db.sql

# 執行初始化腳本
kubectl exec -n order-system $POD_NAME -- psql -U orderuser -d orderdb -f /tmp/init-db.sql
```

## 資料庫模型

### Orders (訂單表)

| 欄位 | 類型 | 說明 |
|------|------|------|
| id | Integer | 主鍵 |
| order_number | String | 訂單號 (唯一) |
| customer_name | String | 客戶姓名 |
| customer_address | String | 客戶地址 |
| status | Enum | 訂單狀態 |
| order_date | DateTime | 下單時間 |
| estimated_delivery | DateTime | 預計送達時間 |
| subtotal | Float | 小計 |
| shipping_fee | Float | 運費 |
| tax | Float | 稅金 |
| discount | Float | 折扣 |
| total | Float | 總計 |

### Order Items (訂單項目表)

| 欄位 | 類型 | 說明 |
|------|------|------|
| id | Integer | 主鍵 |
| order_id | Integer | 訂單 ID (外鍵) |
| product_name | String | 商品名稱 |
| quantity | Integer | 數量 |
| price | Float | 單價 |
| color | String | 顏色 (可選) |
| size | String | 尺寸 (可選) |
| image_url | String | 圖片 URL (可選) |

## 訂單狀態

- `pending` - 待處理
- `processing` - 處理中
- `shipped` - 已出貨
- `delivered` - 已送達
- `cancelled` - 已取消

## 環境變數

| 變數名 | 說明 | 預設值 |
|--------|------|--------|
| DATABASE_URL | PostgreSQL 連接字串 | postgresql://orderuser:orderpass@localhost:5432/orderdb |

## Kubernetes 資源配置

### PostgreSQL

- **副本數**: 1
- **存儲**: 10Gi PVC
- **資源限制**:
  - CPU: 250m-500m
  - Memory: 256Mi-512Mi

### 應用服務

- **副本數**: 3 (可擴展)
- **服務類型**: LoadBalancer
- **資源限制**:
  - CPU: 100m-200m
  - Memory: 128Mi-256Mi

## 監控與健康檢查

應用包含以下健康檢查:

- **Liveness Probe**: `/api/health` (每 10 秒檢查一次)
- **Readiness Probe**: `/api/health` (每 5 秒檢查一次)

## 安全性注意事項

⚠️ **生產環境部署前請注意**:

1. 修改 `postgres-secret.yaml` 中的資料庫密碼
2. 使用 Kubernetes Secrets 而非明文存儲敏感信息
3. 啟用 TLS/SSL 加密
4. 配置網路策略限制 Pod 間通信
5. 設置適當的 RBAC 權限

## 擴展建議

- [ ] 添加用戶認證與授權 (JWT)
- [ ] 實現訂單搜索與過濾
- [ ] 添加分頁功能
- [ ] 集成支付網關
- [ ] 添加郵件通知
- [ ] 實現訂單導出功能 (CSV/PDF)
- [ ] 添加單元測試和集成測試
- [ ] 實現 CI/CD 流程
- [ ] 添加 Prometheus 監控
- [ ] 配置 Ingress 和域名

## 故障排除

### 應用無法連接資料庫

```bash
# 檢查 PostgreSQL 狀態
kubectl logs -n order-system -l app=postgres

# 檢查應用日誌
kubectl logs -n order-system -l app=order-api
```

### 重啟服務

```bash
# 重啟 PostgreSQL
kubectl rollout restart deployment/postgres -n order-system

# 重啟應用
kubectl rollout restart deployment/order-api -n order-system
```

## 授權

MIT License

## 聯絡方式

如有問題或建議，請提交 Issue 或 Pull Request。

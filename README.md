# 商品購入与履历照会システム

演示项目使用 Vue3、Python Flask、PostgreSQL 构建的电商系统。

## 项目特性

- 用户认证与授权（JWT）
- 商品浏览和搜索功能
- 购物车管理
- 订单管理和订单历史
- 用户资料管理
- 响应式设计
- Docker 容器化

## 技术栈

### 前端
- Vue 3
- Vue Router
- Axios
- Pinia (状态管理)
- JavaScript

### 后端
- Python Flask
- Flask-SQLAlchemy (ORM)
- Flask-JWT-Extended (JWT认证)
- PostgreSQL

### 部署
- Docker
- Docker Compose

## 快速开始

### 前置要求
- Docker Desktop (已安装在 WSL Ubuntu)
- 或者 Node.js 20+, Python 3.11+, PostgreSQL 15+

### 使用 Docker Compose 运行

```bash
cd project
docker-compose up
```

然后访问：
- 前端：http://localhost:5173
- 后端 API：http://localhost:5000
- 数据库：localhost:5432

### 初始登录凭证

- 邮箱：test@example.com
- 密码：test

### 本地开发（不使用 Docker）

#### 后端设置

```bash
cd backend

# 创建虚拟环境
python -m venv venv

# 激活虚拟环境
# Linux/Mac
source venv/bin/activate
# Windows
venv\Scripts\activate

# 安装依赖
pip install -r requirements.txt

# 设置环境变量
export DATABASE_URL=postgresql://postgres:postgres@localhost:5432/shop_db
export JWT_SECRET_KEY=your-secret-key

# 初始化数据库
python init_db.py

# 运行应用
python run.py
```

#### 前端设置

```bash
cd frontend

# 安装依赖
npm install

# 启动开发服务器
npm run dev
```

## API 端点

### 认证
- `POST /api/auth/register` - 用户注册
- `POST /api/auth/login` - 用户登录
- `GET /api/auth/profile` - 获取个人资料
- `PUT /api/auth/profile` - 更新个人资料

### 商品
- `GET /api/products` - 获取商品列表
- `GET /api/products/<id>` - 获取商品详情
- `GET /api/products/search` - 搜索商品
- `GET /api/products/categories` - 获取分类列表

### 购物车
- `GET /api/cart` - 获取购物车
- `POST /api/cart/items` - 添加到购物车
- `PUT /api/cart/items/<id>` - 更新购物车商品
- `DELETE /api/cart/items/<id>` - 删除购物车商品
- `DELETE /api/cart` - 清空购物车

### 订单
- `POST /api/orders` - 创建订单
- `GET /api/orders` - 获取订单列表
- `GET /api/orders/<id>` - 获取订单详情
- `GET /api/orders/statistics` - 获取购买统计

## 项目结构

```
project/
├── backend/
│   ├── app/
│   │   ├── models/         # 数据模型
│   │   ├── routes/         # API 路由
│   │   └── services/       # 业务逻辑
│   ├── config.py           # 配置文件
│   ├── run.py              # 应用入口
│   ├── init_db.py          # 数据库初始化
│   ├── requirements.txt    # Python 依赖
│   └── Dockerfile
│
├── frontend/
│   ├── src/
│   │   ├── components/     # 可复用组件
│   │   ├── pages/          # 页面组件
│   │   ├── services/       # API 服务
│   │   ├── stores/         # Pinia 状态管理
│   │   ├── router/         # Vue Router 配置
│   │   ├── App.vue
│   │   └── main.js
│   ├── index.html
│   ├── vite.config.js
│   ├── package.json
│   └── Dockerfile
│
└── docker-compose.yml      # Docker 编排文件

```

## 主要页面说明

### 用户认证
- **ログイン** (login) - 用户登录页面
- **登録** (register) - 用户注册页面

### 首页与商品
- **ホーム** (home) - 首页，展示推荐商品
- **商品一覧** (products) - 商品列表，支持分类和搜索
- **商品詳細** (product-detail) - 商品详情页

### 购物与订单
- **ショッピングカート** (cart) - 购物车
- **ご注文手続き** (checkout) - 订单结账流程
- **注文履歴** (orders) - 订单历史列表
- **注文詳細** (order-detail) - 订单详情

### 用户管理  
- **プロフィール** (profile) - 用户个人资料页

## 开发指南

### 添加新页面

1. 在 `src/pages/` 创建新的 Vue 组件
2. 在 `src/router/index.js` 中添加路由
3. 在需要的地方使用 `RouterLink` 导航

### 添加新 API 

1. 在 `backend/app/routes/` 中创建新的蓝图
2. 在 `backend/app/__init__.py` 中注册蓝图
3. 在 `frontend/src/services/` 中创建相应的服务

### 状态管理

使用 Pinia 进行状态管理。所有 Store 位于 `src/stores/`：
- `authStore.js` - 认证状态
- `productStore.js` - 商品状态
- `cartStore.js` - 购物车状态

## 故障排除

### 数据库连接错误
确保 PostgreSQL 服务正在运行，并且 DATABASE_URL 环境变量正确设置。

### CORS 错误
检查后端的 CORS 配置，确保允许前端的源。

### 前端无法连接到后端
验证 API 端点 URL 配置。在开发环境中，通常是 `http://localhost:5000`。

## 许可证

MIT License

## 联系方式

如有问题或建议，请通过项目 issue 提出。

## 日本語

このプロジェクトは、Vue3 をフロントエンド、Flask をバックエンド、PostgreSQL をデータベースとして使用するサンプルの EC システムです。主な機能はユーザー認証、商品検索、カート管理、注文処理、および注文履歴の表示です。Docker と Docker Compose を使用してローカル環境で簡単に立ち上げられます。開発時は Node.js と Python の仮想環境を使用してください。

## English

This project is a sample e-commerce system using Vue 3 for the frontend, Flask for the backend, and PostgreSQL for data storage. Key features include user authentication, product browsing and search, cart management, order processing, and order history. It can be easily started with Docker and Docker Compose. For local development, use Node.js for the frontend and a Python virtual environment for the backend.

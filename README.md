# PulseFit 健身管理平台

一个前后端分离、可部署上线的健身训练管理平台。后端使用 FastAPI + SQLAlchemy 2 异步 + MySQL，前端使用 Vue 3 + Vite + TypeScript + Tailwind CSS，AI 助手基于 LangChain 与 OpenAI API。

## 功能

- 用户注册、登录、当前用户查询
- 训练计划创建、编辑、删除、筛选与分页
- 每日打卡、历史记录、连续训练天数与统计概览
- AI 健身问答、个性化训练计划推荐、会话历史
- 环境变量、CORS、结构化日志、统一异常处理、Alembic 迁移
- Nginx 静态托管与 API 反向代理示例

## 目录

```text
fitness-web/
├── backend/    FastAPI API 服务
├── frontend/   Vue 3 前端
├── deploy/     部署配置
└── docker-compose.yml
```

## 本地开发

### 1. 后端

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -e .
copy .env.example .env
alembic upgrade head
python -m uvicorn app.app:app --reload --host 0.0.0.0 --port 8000
```

如果没有 Alembic 环境，也可以先执行开发辅助脚本建表：

```bash
python -m db.init_db
```

### 2. 前端

```bash
cd frontend
npm install
copy .env.example .env
npm run dev
```

前端默认运行在 `http://localhost:5173`，通过 Vite 代理访问 `http://localhost:8000/api`。

## 环境变量

后端 `backend/.env.example` 包含：

- `DATABASE_URL`：MySQL 异步连接串
- `JWT_SECRET`：JWT 签名密钥，上线前必须修改
- `OPENAI_API_KEY`：OpenAI API Key
- `OPENAI_MODEL`：模型名称，默认 `gpt-4o-mini`
- `OPENAI_BASE_URL`：可选，兼容 OpenAI 的接口地址
- `CORS_ORIGINS`：允许访问的正式域名，多个用逗号分隔

前端 `frontend/.env.example` 包含：

- `VITE_API_BASE_URL`：API 基础地址
- `VITE_APP_TITLE`：站点标题

真实密钥不要提交到版本库。未配置 `OPENAI_API_KEY` 时，AI 助手会自动进入规则建议模式，站点其他功能不受影响。

## 测试

```bash
cd backend
pytest -q
cd ../frontend
npm run build
```

## 生产部署

1. 修改 `backend/.env`，配置正式 MySQL、JWT_SECRET、OpenAI Key 与 CORS_ORIGINS。
2. 执行 `alembic upgrade head` 初始化数据库结构。
3. 执行 `cd frontend && npm run build` 生成 `frontend/dist`。
4. 参考 `deploy/nginx.conf.example` 托管静态资源并反向代理 `/api`。
5. 后端可用 Uvicorn 或 Gunicorn 启动：

```bash
python -m uvicorn app.app:app --host 0.0.0.0 --port 8000
```

也可使用根目录 `docker-compose.yml` 启动 MySQL、API 与 Nginx。

# TaskFlow API

一个用于求职练习的企业级任务管理 API：uv + FastAPI + SQLAlchemy 2.0 + MySQL + JWT + pytest。

## 功能

- 用户注册 / 登录（bcrypt 加盐哈希 + JWT 鉴权）
- 任务的增删改查（RESTful，PATCH 部分更新）
- 每个用户只能访问自己的任务（水平越权防护）
- 12 个 pytest 自动化用例，SQLite 内存库隔离，不污染业务数据
- Alembic 数据库迁移管理表结构版本
- 分层架构：路由 → 依赖 → CRUD → 模型

## 快速开始

```bash
# 1. 安装依赖
uv sync

# 2. 配置
cp .env.example .env      # Windows CMD/PowerShell 用 copy
# 编辑 .env 里的 DATABASE_URL，改成你的 MySQL 账号密码

# 3. 在 MySQL 里建库
mysql -u root -p -e "CREATE DATABASE IF NOT EXISTS taskflow DEFAULT CHARSET utf8mb4;"

# 4. 建表（用 Alembic 迁移）
uv run alembic upgrade head

# 5. 启动
uv run uvicorn app.main:app --reload
```

## 数据库迁移

表结构变更通过 Alembic 管理。修改 `app/models/` 里的模型后：

```bash
# 生成迁移脚本（自动对比模型与数据库的差异）
uv run alembic revision --autogenerate -m "加了个字段"

# 应用到数据库
uv run alembic upgrade head
```

`alembic/versions/` 里的脚本就是数据库结构的历史记录，随代码一起提交。

打开 <http://127.0.0.1:8000/docs> 使用 Swagger 交互文档。

## 测试

```bash
uv run pytest -v
uv run pytest --cov=app --cov-report=term-missing
```

测试使用 SQLite 内存数据库并通过 `app.dependency_overrides` 替换 `get_db`，无需启动 MySQL。

## 接口一览

| 方法 | 路径 | 说明 | 需要 Token |
|---|---|---|---|
| POST | `/api/v1/auth/register` | 注册 | 否 |
| POST | `/api/v1/auth/login` | 登录拿 Token | 否 |
| GET | `/api/v1/tasks` | 任务列表 | 是 |
| POST | `/api/v1/tasks` | 新建任务 | 是 |
| GET | `/api/v1/tasks/{id}` | 任务详情 | 是 |
| PATCH | `/api/v1/tasks/{id}` | 部分更新 | 是 |
| DELETE | `/api/v1/tasks/{id}` | 删除 | 是 |
| GET | `/health` | 健康检查 | 否 |

## 目录结构

```
app/
├── main.py          # 入口
├── config.py        # 配置（读 .env）
├── database.py      # 引擎 / Session / get_db
├── core/security.py # 密码哈希 + JWT
├── models/          # ORM 模型
├── schemas/         # pydantic 校验
├── crud/            # 数据库操作
└── api/             # 路由与依赖注入
scripts/init_db.py   # 建表脚本
tests/               # pytest 用例
```

## 生产环境提醒

本项目为求职练习用途，以下点在真实企业项目中必须补齐：

- 用 **Alembic** 管理数据库迁移，而不是 `create_all`
- JWT 加 **refresh token + 黑名单**（解决令牌无法主动失效的问题）
- 加限流、CORS 白名单、请求日志、结构化异常处理
- 密钥通过环境变量 / 密钥管理服务注入，绝不进 Git

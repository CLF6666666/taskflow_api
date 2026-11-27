import pytest_asyncio

from app.database import get_db,Base
from sqlalchemy.ext.asyncio import AsyncSession,create_async_engine
from httpx import AsyncClient,ASGITransport
from app.main import app
from app.config import settings
from app import models


from sqlalchemy.pool import StaticPool

test_engine = create_async_engine(
    settings.test_database_url,
    echo=settings.debug,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)


@pytest_asyncio.fixture(scope="function", autouse=True)
async def create_test_table():
    async with test_engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)



@pytest_asyncio.fixture(scope="function")
async def db_session():
    async with test_engine.connect() as connection:
        transaction = await connection.begin()
        session = AsyncSession(bind=connection,
                               join_transaction_mode="create_savepoint",
                               expire_on_commit = False)
        yield session
        await session.rollback()
        await transaction.close()
        await test_engine.dispose()


@pytest_asyncio.fixture(scope="function")
async def client(db_session):
    async def override_get_db():
        yield db_session
    app.dependency_overrides[get_db] = override_get_db
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport,
                           base_url = 'http://test') as ac:
        yield ac
    app.dependency_overrides.clear()

@pytest_asyncio.fixture(scope="function")
async def auth_headers(client):
    # ① 注册一个测试用户（因为回滚，每个测试开始库都是空的）
    await client.post(
        "/api/v1/auth/register",
        json={"username": "chen", "email": "chen@test.com", "password": "123456"},
    )
    # ② 登录换 token（登录接口收表单，用 data= 不是 json=）
    resp = await client.post(
        "/api/v1/auth/login",
        data={"username": "chen", "password": "123456"},
    )
    # ③ 从响应里取 token
    token = resp.json()["access_token"]
    # ④ 拼成请求头返回
    return {"Authorization": f"Bearer {token}"}



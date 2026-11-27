from sqlalchemy.ext.asyncio import create_async_engine,async_sessionmaker,AsyncSession
from sqlalchemy.orm import DeclarativeBase,mapped_column
from app.config import settings
from sqlalchemy import func,DateTime

# engine 是“连接池 + 方言”的入口，负责真正和 MySQL 对话
async_engine = create_async_engine(
    settings.database_url,
    echo=settings.debug,
    pool_size = 20,
    max_overflow = 20 # 开发期把 SQL 打到控制台，方便你观察 ORM 生成的语句
)

# 一个 Session 就是一次“对话单元”，所有增删改查都通过它
AsyncSessionLocal = async_sessionmaker(bind=async_engine,
                                       class_ = AsyncSession,
                                       expire_on_commit = False
                                       )

# 所有模型类都继承它，Base.metadata 里保存了全部表的定义
class Base(DeclarativeBase):
    created_at = mapped_column(DateTime,
                               insert_default=func.now(),
                               comment = '创建时间')


async def get_db():
    """FastAPI 依赖：每个请求拿一个 Session，用完自动关闭。"""
    async with AsyncSessionLocal() as session:
         yield session



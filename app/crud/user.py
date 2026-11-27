from app.database import AsyncSession
from app.schemas.user import UserCreate
from app.models.user import User
from app.core.security import hash_password
from sqlalchemy import select

async def add_user(db:AsyncSession,
                   user: UserCreate):
    hash_pd = hash_password(user.password)
    new_user = User(username= user.username,
                    email= user.email,
                    hashed_password= hash_pd)
    db.add(new_user)
    await db.commit()
    return new_user

async def get_by_username(db:AsyncSession,
                   user_name:str):
    result = await db.execute(select(User).where(User.username == user_name))
    return result.scalar_one_or_none()

async def get_by_email(db:AsyncSession,
                       user_email:str):
    result = await db.execute(select(User).where(User.email == user_email))
    return result.scalar_one_or_none()



import jwt
from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from app.core.security import get_token
from app.database import AsyncSession,get_db
from app.crud.user import get_by_username






oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/login")
async def get_current_user(token: str=Depends(oauth2_scheme),
                        db: AsyncSession = Depends(get_db)):
    try:
        token_base = get_token(token)
    except jwt.PyJWTError:
        raise HTTPException(status_code=401,
                            detail="无效登录凭证")
    username = token_base["sub"]
    owner = await get_by_username(db, username)
    return owner.id

from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from app.crud.user import get_by_email,get_by_username,add_user
from app.database import AsyncSession,get_db
from app.schemas.user import UserCreate,UserOut
from app.core.security import verify_password,create_token


router = APIRouter(prefix="/auth",tags = ['注册登录'])


@router.post("/register",response_model=UserOut,status_code=201)
async def register(user: UserCreate,
                   db:AsyncSession = Depends(get_db)):
    if not await get_by_email(db,user.email) and not await get_by_username(db,user.username):
        return await add_user(db,user)
    raise HTTPException(status_code=400,
                        detail="用户名或邮箱重复")

@router.post("/login")
async def login(form_data= Depends(OAuth2PasswordRequestForm),
                db:AsyncSession = Depends(get_db)):
    user = await get_by_username(db,form_data.username)
    if not user or not verify_password(form_data.password,
                                            user.hashed_password):
        raise HTTPException(status_code=401,
                            detail="用户名或密码不正确")
    return create_token(user.username)















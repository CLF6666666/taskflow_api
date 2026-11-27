import jwt
import bcrypt
from fastapi import HTTPException

from app.schemas.user import Token
from app.config import settings
from datetime import datetime,timezone,timedelta

def hash_password(password:str):
    return bcrypt.hashpw(
        password.encode("utf-8"),
        bcrypt.gensalt()
    ).decode("utf-8")

def verify_password(password:str,
                    hashed_password:str):
    try:
        return bcrypt.checkpw(
            password.encode("utf-8"),
            hashed_password.encode("utf-8")
        )
    except ValueError:
        return False


def create_token(username:str):
    expire_time = datetime.now(timezone.utc) + timedelta(minutes = settings.access_token_expire_minutes)
    token_base = {'sub':username,
                  'exp':expire_time}
    token = jwt.encode(token_base.copy(),settings.secret_key,algorithm=settings.algorithm)
    return Token(access_token=token)


def get_token(token):
        token_base = jwt.decode(token,settings.secret_key,algorithms=settings.algorithm)
        return token_base

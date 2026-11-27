from fastapi import FastAPI

from app import models  # noqa: F401 —— 导入模型，让 Base.metadata 认识所有表
from app.api.v1 import router as v1_router
from app.config import settings
from app.exception import register_exception_handlers

app = FastAPI(title=settings.app_name, debug=settings.debug)
register_exception_handlers(app)
app.include_router(v1_router)


@app.get("/health", tags=["运维"])
def health():
    return {"status": "ok"}

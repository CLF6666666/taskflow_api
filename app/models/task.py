from app.database import Base
from sqlalchemy.orm import mapped_column
from sqlalchemy import Integer,String,Boolean,ForeignKey

class Task(Base):
    __tablename__ = "tasks"
    id = mapped_column(Integer, primary_key=True)
    title = mapped_column(String(200))
    description = mapped_column(String(1000),nullable=True)
    completed = mapped_column(Boolean,default=False)
    priority = mapped_column(Integer, server_default ='0')
    owner_id = mapped_column(Integer,ForeignKey("users.id"))

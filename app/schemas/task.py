from pydantic import BaseModel


class TaskCreate(BaseModel):
    title: str
    description: str


class TaskUpdate(BaseModel):
    title: str|None = None
    description: str|None = None
    completed: bool|None = None

class TaskOut(BaseModel):
    id: int
    title: str
    description: str
    completed: bool
    owner_id: int
    model_config = {'from_attributes': True}
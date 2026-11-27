from app.database import AsyncSession
from sqlalchemy import select
from app.models.task import Task
from app.schemas.task import TaskCreate, TaskUpdate


async def list_by_owner(db:AsyncSession,
                        owner_id:int):
    result = await db.execute(select(Task).where(Task.owner_id == owner_id))
    return result.scalars().all()

async def get(db:AsyncSession,
                    task_id:int,
                    owner_id:int):
    result = await db.execute(select(Task).where(Task.id == task_id,
                                                 Task.owner_id == owner_id))
    return result.scalar_one_or_none()

async def create_task(db:AsyncSession,
                      task: TaskCreate,
                      owner_id:int):
    new_task = Task(title=task.title,
                    description=task.description,
                    owner_id = owner_id)
    db.add(new_task)
    await db.commit()
    return new_task

async def update(db:AsyncSession,
                 task:Task,
                 task_update: TaskUpdate):
    for field, value in task_update.model_dump(exclude_unset=True).items():
        setattr(task, field, value)
    await db.commit()
    return task


async def delete(db:AsyncSession,
                 task:Task):
    await db.delete(task)
    await db.commit()
    return task




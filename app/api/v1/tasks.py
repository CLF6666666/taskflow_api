from fastapi import APIRouter, Depends, HTTPException
from app.database import AsyncSession,get_db
from app.crud.task import list_by_owner,get,create_task,update,delete
from app.schemas.task import TaskCreate, TaskUpdate
from app.api.deps import get_current_user

router = APIRouter(prefix="/tasks",tags=["任务管理"])

@router.get("")
async def get_tasks(current_owner_id =Depends(get_current_user)
                    ,db:AsyncSession =Depends(get_db)):
    return await list_by_owner(db,current_owner_id)

@router.get("/{task_id}")
async def get_task(task_id:int,
                    current_owner_id= Depends(get_current_user),
                   db:AsyncSession =Depends(get_db)):
        result = await get(db,task_id,current_owner_id)
        if not result:
            raise HTTPException(status_code=404,
                                detail='该任务不存在')
        return result

@router.post("")
async def add_task(task:TaskCreate,
                    current_owner_id= Depends(get_current_user),
                   db:AsyncSession =Depends(get_db)):
    return await create_task(db,task,current_owner_id)


@router.put("/{task_id}")
async def update_task(task_update:TaskUpdate,
                    task_id:int,
                    current_owner_id= Depends(get_current_user),
                    db:AsyncSession =Depends(get_db)):
    task = await get(db,task_id,current_owner_id)
    if not task:
        raise HTTPException(status_code=404,
                            detail='该任务不存在')
    return await update(db,task,task_update)



@router.delete("/{task_id}",status_code=204)
async def delete_task(task_id:int,
                        current_owner_id= Depends(get_current_user),
                      db:AsyncSession =Depends(get_db)):
    task = await get(db,task_id,current_owner_id)
    await delete(db,task)









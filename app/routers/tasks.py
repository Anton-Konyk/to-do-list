from fastapi import APIRouter, status, HTTPException

from schemas import Task, TaskCreate, TaskUpdate
from storage import storage_inst

router = APIRouter(prefix="/tasks", tags=["tasks"])


@router.get("/", response_model=list[Task], status_code=status.HTTP_200_OK)
def get_tasks():
    return storage_inst.list_tasks()


@router.post("/", response_model=Task, status_code=status.HTTP_201_CREATED)
def create_task(task: TaskCreate):
    return storage_inst.create_task(task.dict())


@router.put("/{task_id}", response_model=Task, status_code=status.HTTP_200_OK)
def update_task(task_id: int, task: TaskUpdate):
    updated = storage_inst.update_task(task_id, task.dict())
    if not updated:
        raise HTTPException(
            status_code=404,
            detail=f"Task with id:{task_id} not found."
        )
    return updated


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: int):
    success = storage_inst.delete_task(task_id)
    if not success:
        raise HTTPException(
            status_code=404,
            detail=f"Task with id:{task_id} not found."
        )
    return None

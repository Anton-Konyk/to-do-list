from fastapi import APIRouter

router = APIRouter(prefix="/tasks", tags=["tasks"])

# Temporary in-memory storage
fake_tasks = [
    {"id": 1, "title": "First task", "completed": False},
    {"id": 2, "title": "Second task", "completed": True},
]


@router.get("/")
def get_tasks():
    # Return all tasks (fake for now)
    return fake_tasks


@router.post("/")
def create_task():
    # Placeholder for creating a task
    return {"message": "Task created (stub)"}


@router.put("/{task_id}")
def update_task(task_id: int):
    # Placeholder for updating a task
    return {"message": f"Task {task_id} updated (stub)"}


@router.delete("/{task_id}")
def delete_task(task_id: int):
    # Placeholder for deleting a task
    return {"message": f"Task {task_id} deleted (stub)"}

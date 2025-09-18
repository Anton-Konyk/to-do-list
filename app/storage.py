from typing import Dict
from itertools import count
from threading import Lock
from schemas import Task


class TaskStorage:
    def __init__(self):
        self._tasks: Dict[int, Task] = {}
        self._id_counter = count(1)
        self._lock = Lock()

    def reset(self):
        self._tasks: Dict[int, Task] = {}
        self._id_counter = count(1)

    def list_tasks(self):
        return list(self._tasks.values())

    def create_task(self, task_data: dict) -> Task:
        with self._lock:
            task_id = next(self._id_counter)
            task = Task(id=task_id, **task_data)
            self._tasks[task_id] = task
            return task

    def update_task(self, task_id: int, task_data: dict) -> Task | None:
        with self._lock:
            if task_id not in self._tasks:
                return None
            task = Task(id=task_id, **task_data)
            self._tasks[task_id] = task
            return task

    def delete_task(self, task_id: int) -> bool:
        with self._lock:
            return self._tasks.pop(task_id, None) is not None

    def get_task(self, task_id: int) -> Task | None:
        return self._tasks.get(task_id)


storage_inst = TaskStorage()

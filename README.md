# fastApiToDoList

A simple RESTful To-Do List API.
A backend-only application that allows you to create, update, delete, and list tasks stored in memory.
The project includes request validation via Pydantic and unit tests via pytest.

Technologies used in the implementation:
Python 3.12 + FastAPI + Pydantic + pytest

## Features

*  CRUD endpoints for tasks:
GET /tasks/ — list all tasks
POST /tasks/ — create a new task
PUT /tasks/{id} — update a task
DELETE /tasks/{id} — delete a task

*  In-memory storage with auto-incremented task IDs
*  Pydantic schemas for validation and serialization
*  Automatic interactive API docs: Swagger UI & ReDoc
![swagger.png](swagger.png)
*  Unit tests for positive and negative scenarios
![tests_result.png](tests_result.png)
import pytest
from fastapi.testclient import TestClient
from main import app
from storage import storage_inst


@pytest.fixture
def client():
    storage_inst.reset()
    test_client = TestClient(app)
    yield test_client
    storage_inst.reset()


def test_get_tasks_empty(client):
    response = client.get("/tasks/")
    assert response.status_code == 200
    assert response.json() == []


def test_create_task(client):
    response = client.post("/tasks/", json={"title": "Learn FastAPI"})
    assert response.status_code == 201
    data = response.json()
    assert data["id"] == 1
    assert data["title"] == "Learn FastAPI"
    assert data["completed"] is False


def test_get_tasks_after_create(client):
    client.post("/tasks/", json={"title": "First"})
    client.post("/tasks/", json={"title": "Second", "completed": True})
    response = client.get("/tasks/")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2
    assert data[0]["title"] == "First"
    assert data[1]["completed"] is True


def test_update_task_success(client):
    client.post("/tasks/", json={"title": "Old title"})
    response = client.put(
        "/tasks/1",
        json={"title": "New title", "completed": True}
    )
    assert response.status_code == 200
    updated = response.json()
    assert updated["id"] == 1
    assert updated["title"] == "New title"
    assert updated["completed"] is True


def test_update_task_not_found(client):
    response = client.put(
        "/tasks/999",
        json={"title": "Ghost", "completed": False}
    )
    assert response.status_code == 404
    assert response.json()["detail"] == "Task with id:999 not found."


def test_delete_task_success(client):
    client.post("/tasks/", json={"title": "To delete"})
    response = client.delete("/tasks/1")
    assert response.status_code == 204
    assert response.text == ""
    response = client.get("/tasks/")
    assert response.json() == []


def test_delete_task_not_found(client):
    response = client.delete("/tasks/999")
    assert response.status_code == 404
    assert "not found" in response.json()["detail"].lower()


def test_create_invalid_task(client):
    # title must be string
    response = client.post("/tasks/", json={"title": 123})
    assert response.status_code == 422

    # title is absent
    response = client.post("/tasks/", json={"completed": True})
    assert response.status_code == 422

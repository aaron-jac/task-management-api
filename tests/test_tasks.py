import pytest
from sqlalchemy.exc import SQLAlchemyError
from services import task_service


@pytest.fixture
def created_task(client):
    response = client.post(
        "/tasks",
        json={
            "title": "Learn FastAPI",
            "description": "Practice backend development",
            "completed": False
        }
    )

    assert response.status_code == 201

    return response.json()


def test_create_task(client):
    response = client.post(
        "/tasks",
        json={
            "title": "Learn FastAPI",
            "description": "Practice backend development",
            "completed": False
        }
    )

    assert response.status_code == 201

    data = response.json()

    assert data["title"] == "Learn FastAPI"
    assert data["description"] == "Practice backend development"
    assert data["completed"] is False
    assert "id" in data


def test_get_task(client, created_task):
    task_id = created_task["id"]

    response = client.get(f"/tasks/{task_id}")

    assert response.status_code == 200
    assert response.json()["id"] == task_id
    assert response.json()["title"] == "Learn FastAPI"


def test_update_task(client, created_task):
    task_id = created_task["id"]

    response = client.put(
        f"/tasks/{task_id}",
        json={
            "title": "FastAPI completed",
            "completed": True
        }
    )

    assert response.status_code == 200
    assert response.json()["title"] == "FastAPI completed"
    assert response.json()["completed"] is True


def test_delete_task(client, created_task):
    task_id = created_task["id"]

    response = client.delete(f"/tasks/{task_id}")

    assert response.status_code == 204

    response = client.get(f"/tasks/{task_id}")

    assert response.status_code == 404


def test_task_filters(client, created_task):
    response = client.post(
        "/tasks",
        json={
            "title": "Review DBMS",
            "completed": True
        }
    )

    assert response.status_code == 201

    response = client.get(
        "/tasks",
        params={
            "completed": True,
            "search": "review"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert len(data) == 1
    assert data[0]["title"] == "Review DBMS"

    response = client.get(
        "/tasks",
        params={
            "skip": 1,
            "limit": 1
        }
    )

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["title"] == "Review DBMS"

def test_database_error(client, monkeypatch):

    def simulate_error(*args, **kwargs):
        raise SQLAlchemyError("Simulated database failure")

    monkeypatch.setattr(
        task_service,
        "get_tasks",
        simulate_error
    )

    response = client.get("/tasks")

    assert response.status_code == 500
    assert response.json()["detail"] == "Internal server error"

@pytest.mark.parametrize(
    "payload",
    [
        {},
        {"title": ""},
        {"title": "a" * 101}
    ]
)
def test_invalid_task(payload, client):
    response = client.post("/tasks", json=payload)

    assert response.status_code == 422


def test_task_not_found(client):
    response = client.get("/tasks/999999")

    assert response.status_code == 404


def test_invalid_pagination(client):
    response = client.get(
        "/tasks",
        params={"skip": -1}
    )

    assert response.status_code == 422
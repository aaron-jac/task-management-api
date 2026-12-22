from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_openapi():
    response = client.get("/openapi.json")

    assert response.status_code == 200

def test_get_tasks(client):
    response = client.get("/tasks")

    assert response.status_code == 200
    assert response.json() == []
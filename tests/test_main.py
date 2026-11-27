import pytest
from fastapi.testclient import TestClient

from main import app, tasks

client = TestClient(app)


@pytest.fixture(autouse=True)
def clear_tasks() -> None:
    tasks.clear()


def test_create_task() -> None:
    response = client.post("/tasks", json={"title": "Study", "priority": 3})
    assert response.status_code == 201
    assert response.json() == {"id": 1, "title": "Study", "priority": 3}


def test_get_task() -> None:
    client.post("/tasks", json={"title": "Study", "priority": 3})
    response = client.get("/tasks/1")
    assert response.status_code == 200
    assert response.json()["title"] == "Study"


def test_missing_task() -> None:
    assert client.get("/tasks/999").status_code == 404


def test_invalid_id() -> None:
    assert client.get("/tasks/abc").status_code == 422


@pytest.mark.parametrize("title", ["", "   ", "a" * 101])
def test_invalid_title(title: str) -> None:
    assert client.post("/tasks", json={"title": title, "priority": 3}).status_code == 422


@pytest.mark.parametrize("priority", [0, 6, "high", "3"])
def test_invalid_priority(priority: int | str) -> None:
    assert client.post("/tasks", json={"title": "Study", "priority": priority}).status_code == 422


@pytest.mark.parametrize("title,priority", [("a", 1), ("a" * 100, 5)])
def test_boundaries(title: str, priority: int) -> None:
    assert client.post("/tasks", json={"title": title, "priority": priority}).status_code == 201


def test_missing_field() -> None:
    assert client.post("/tasks", json={"title": "Study"}).status_code == 422

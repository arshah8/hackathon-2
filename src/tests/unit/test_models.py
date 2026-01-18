from src.models.task import Task
from datetime import datetime

def test_task_creation():
    task = Task(id=1, description="Test task")
    assert task.id == 1
    assert task.description == "Test task"
    assert task.status == "pending"
    assert task.created_at is not None
    assert task.updated_at is not None

def test_task_to_dict():
    task = Task(id=1, description="Test task")
    data = task.to_dict()
    assert data["id"] == 1
    assert data["description"] == "Test task"
    assert data["status"] == "pending"

def test_task_from_dict():
    data = {
        "id": 1,
        "description": "Test task",
        "status": "completed",
        "created_at": "2023-01-01T00:00:00+00:00",
        "updated_at": "2023-01-01T00:00:00+00:00"
    }
    task = Task.from_dict(data)
    assert task.id == 1
    assert task.description == "Test task"
    assert task.status == "completed"

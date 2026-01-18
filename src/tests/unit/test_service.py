import pytest
from src.services.task_service import TaskService
from src.services.storage import StorageService
from src.models.task import Task

@pytest.fixture
def task_service(mock_storage_file):
    storage = StorageService(mock_storage_file)
    return TaskService(storage)

def test_add_task(task_service):
    task = task_service.add_task("Buy milk")
    assert task.id == 1
    assert task.description == "Buy milk"
    assert task.status == "pending"

    # Verify persistence
    loaded = task_service.list_tasks()
    assert len(loaded) == 1
    assert loaded[0] == task

def test_list_tasks(task_service):
    task_service.add_task("Task 1")
    task_service.add_task("Task 2")

    tasks = task_service.list_tasks()
    assert len(tasks) == 2

def test_complete_task(task_service):
    task = task_service.add_task("Task to complete")
    completed = task_service.complete_task(task.id)

    assert completed.status == "completed"
    assert completed.id == task.id

    # Check list filter
    pending = task_service.list_tasks(status="pending")
    assert len(pending) == 0

    done = task_service.list_tasks(status="completed")
    assert len(done) == 1

def test_delete_task(task_service):
    task = task_service.add_task("Task to delete")
    result = task_service.delete_task(task.id)
    assert result is True

    tasks = task_service.list_tasks()
    assert len(tasks) == 0

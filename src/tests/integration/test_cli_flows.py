import pytest
from src.services.task_service import TaskService
from src.services.storage import StorageService

@pytest.fixture
def service(mock_storage_file):
    storage = StorageService(mock_storage_file)
    return TaskService(storage)

def test_flow_add_and_list_tasks(service):
    """
    User Story: Add a task and see it in the list.
    """
    # 1. Add Task
    t1 = service.add_task("Buy groceries")
    assert t1.id == 1
    assert t1.description == "Buy groceries"
    assert t1.status == "pending"

    # 2. List Tasks
    tasks = service.list_tasks()
    assert len(tasks) == 1
    assert tasks[0].description == "Buy groceries"

def test_flow_update_task(service):
    """
    User Story: Update a task's description.
    """
    t1 = service.add_task("Buy milk")

    # Update
    updated = service.update_task(t1.id, "Buy oat milk")
    assert updated.description == "Buy oat milk"

    # Verify persistence
    tasks = service.list_tasks()
    assert tasks[0].description == "Buy oat milk"

def test_flow_complete_task(service):
    """
    User Story: Complete a task.
    """
    t1 = service.add_task("Walk dog")

    # Complete
    completed = service.complete_task(t1.id)
    assert completed.status == "completed"

    # List pending (should be empty)
    pending = service.list_tasks("pending")
    assert len(pending) == 0

    # List completed
    done = service.list_tasks("completed")
    assert len(done) == 1

def test_flow_delete_task(service):
    """
    User Story: Delete a task.
    """
    t1 = service.add_task("Delete me")

    # Delete
    assert service.delete_task(t1.id) is True

    # Verify gone
    tasks = service.list_tasks()
    assert len(tasks) == 0

    # Verify delete non-existent
    assert service.delete_task(999) is False

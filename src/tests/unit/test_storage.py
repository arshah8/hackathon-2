import pytest
import json
from pathlib import Path
from src.services.storage import StorageService
from src.models.task import Task

def test_load_tasks_empty_file(mock_storage_file):
    service = StorageService(mock_storage_file)
    tasks = service.load_tasks()
    assert tasks == []

def test_save_and_load_tasks(mock_storage_file):
    service = StorageService(mock_storage_file)
    task = Task(id=1, description="Test Storage")

    # Save
    service.save_tasks([task])

    # Verify file content manually
    assert mock_storage_file.exists()
    content = json.loads(mock_storage_file.read_text())
    assert len(content) == 1
    assert content[0]["id"] == 1

    # Load back
    loaded_tasks = service.load_tasks()
    assert len(loaded_tasks) == 1
    assert loaded_tasks[0].id == 1
    assert loaded_tasks[0].description == "Test Storage"

def test_load_tasks_creates_dir(tmp_path):
    # Test that directory is created if it doesn't exist
    new_dir = tmp_path / "deep" / "nested" / "dir"
    file_path = new_dir / "tasks.json"

    service = StorageService(file_path)
    # Just creating service shouldn't necessarily create dir, but saving might,
    # or initialization. Spec doesn't strictly adhere.
    # Let's assume loading a non-existent file returns empty list
    assert service.load_tasks() == []

    # Saving should ensure dir exists
    task = Task(id=1, description="Test")
    service.save_tasks([task])
    assert file_path.exists()

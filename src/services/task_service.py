from typing import List, Optional
from src.services.storage import StorageService
from src.models.task import Task

class TaskService:
    def __init__(self, storage: StorageService):
        self.storage = storage

    def add_task(self, description: str) -> Task:
        """Add a new task."""
        tasks = self.storage.load_tasks()
        new_id = 1
        if tasks:
            new_id = max(t.id for t in tasks) + 1

        task = Task(id=new_id, description=description)
        tasks.append(task)
        self.storage.save_tasks(tasks)
        return task

    def list_tasks(self, status: Optional[str] = None) -> List[Task]:
        """List tasks, optionally filtered by status."""
        tasks = self.storage.load_tasks()
        if status:
            return [t for t in tasks if t.status == status]
        return tasks

    def update_task(self, task_id: int, description: str) -> Optional[Task]:
        """Update a task's description."""
        tasks = self.storage.load_tasks()
        for task in tasks:
            if task.id == task_id:
                task.description = description
                # Update timestamp handled by re-instantiating or just modifying?
                # The data model says updated_at is a field. We should update it.
                # Since Task is a dataclass, we can modify it.
                # But we should probably update the timestamp.
                from datetime import datetime, timezone
                task.updated_at = datetime.now(timezone.utc).isoformat()

                self.storage.save_tasks(tasks)
                return task
        return None

    def complete_task(self, task_id: int) -> Optional[Task]:
        """Mark a task as completed."""
        tasks = self.storage.load_tasks()
        for task in tasks:
            if task.id == task_id:
                task.status = "completed"
                from datetime import datetime, timezone
                task.updated_at = datetime.now(timezone.utc).isoformat()

                self.storage.save_tasks(tasks)
                return task
        return None

    def delete_task(self, task_id: int) -> bool:
        """Delete a task. Returns True if found and deleted."""
        tasks = self.storage.load_tasks()
        initial_len = len(tasks)
        tasks = [t for t in tasks if t.id != task_id]

        if len(tasks) < initial_len:
            self.storage.save_tasks(tasks)
            return True
        return False

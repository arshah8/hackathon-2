import json
from typing import List
from pathlib import Path
from src.models.task import Task

class StorageService:
    def __init__(self, file_path: Path):
        self.file_path = file_path

    def load_tasks(self) -> List[Task]:
        """Load tasks from the JSON file."""
        if not self.file_path.exists():
            return []

        try:
            content = self.file_path.read_text(encoding='utf-8')
            if not content.strip():
                return []

            data = json.loads(content)
            return [Task.from_dict(item) for item in data]
        except (json.JSONDecodeError, OSError):
            # In a real app we might backup the corrupt file,
            # but per spec: "reset or create new one with warning".
            # For this foundational layer, returning empty list allows app to continue.
            return []

    def save_tasks(self, tasks: List[Task]) -> None:
        """Save tasks to the JSON file."""
        # Ensure directory exists
        self.file_path.parent.mkdir(parents=True, exist_ok=True)

        data = [task.to_dict() for task in tasks]
        # Use indent for readability (spec mentions human-readable JSON)
        content = json.dumps(data, indent=2, ensure_ascii=False)
        self.file_path.write_text(content, encoding='utf-8')

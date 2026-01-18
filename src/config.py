import os
from pathlib import Path

# Application configuration
APP_NAME = "todo-cli"
APP_DIR = Path.home() / ".todo-cli"
DATA_FILE_NAME = "tasks.json"
DATA_FILE_PATH = APP_DIR / DATA_FILE_NAME

def ensure_app_dir():
    """Ensure the application directory exists."""
    APP_DIR.mkdir(parents=True, exist_ok=True)

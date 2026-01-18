import pytest
import sys
from pathlib import Path

# Add project root to python path for tests
# Current file: src/tests/conftest.py
# Root is 2 levels up if we consider src as root of package, but imports are 'from src...'
# so we need the directory CONTAINING src.
# root refers to /Users/arshah/hackathon-2
project_root = str(Path(__file__).parents[2])
if project_root not in sys.path:
    sys.path.insert(0, project_root)

@pytest.fixture
def mock_storage_file(tmp_path):
    """Fixture to provide a temporary file path for storage tests."""
    d = tmp_path / "todo_data"
    d.mkdir()
    return d / "tasks.json"

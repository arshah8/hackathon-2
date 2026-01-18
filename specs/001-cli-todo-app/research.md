# Research: CLI Todo Application

**Context**: Building a Python 3.13+ CLI app with no external dependencies (data stored in local JSON).

## Decisions

### 1. Argument Parsing
**Decision**: Use `argparse` (standard library).
**Rationale**:
- Built-in, no installation required.
- Automatically handles help messages (`--help`) and usage errors.
- Subcommand support (`add`, `list`, `update`...) matches requirements perfectly.
**Alternatives Considered**:
- `sys.argv`: Too manual, brittle for complex commands.
- `Click`/`Typer`: Require `pip install`, violation of "no external dependencies" preference for Phase I simple console app unless strictly necessary (User constraint: Python 3.13+, UV mentioned in hackathon doc but spec implies keeping it simple. Plan chose "No external dependencies" to minimize complexity for Phase I).

### 2. Data Persistence
**Decision**: JSON file (`~/.todo-cli/tasks.json`).
**Rationale**:
- Native `json` module in Python.
- Maps 1:1 with Python dictionaries/lists.
- Human-readable for debugging.
**Alternatives Considered**:
- `CSV`: Harder to handle nested data or metadata later; type safety issues (everything is a string).
- `SQLite`: Overkill for Phase I; requires SQL knowledge; `sqlite3` is built-in but adds complexity.
- `Pickle`: Not human-readable; security risks if file shared (though low risk here).

### 3. File Location
**Decision**: `~/.todo-cli/` (user home directory).
**Rationale**:
- Standard convention for CLI tools.
- Persists across sessions.
- Isolated from the source code directory (unlike saving in `src/`).
**Code Snippet**:
```python
import os
from pathlib import Path

APP_DIR = Path.home() / ".todo-cli"
DATA_FILE = APP_DIR / "tasks.json"

# Ensure dir exists
APP_DIR.mkdir(parents=True, exist_ok=True)
```

### 4. Testing Strategy
**Decision**: `pytest` for unit/integration tests.
**Rationale**:
- Industry standard for Python.
- Simple syntax (`assert` statements).
- Easy to run `pytest` command.
**Alternatives Considered**:
- `unittest` (built-in): More verbose (Java-style classes); `pytest` is generally preferred for modern Python dev (can be installed via standard tools or typically available). *Correction*: `pytest` is external but the Hackathon tech stack lists "UV" which implies we can manage dependencies. We will use `pytest` as dev-dependency.

## Verified Assumptions
- Python 3.13+ is installed.
- Standard libraries (`json`, `argparse`, `datetime`, `typing`, `pathlib`) are sufficient for runtime.

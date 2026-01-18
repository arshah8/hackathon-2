# Quickstart: CLI Todo App

## Prerequisites
- Python 3.13+

## Installation
Currently runs from source.

```bash
# Clone repository
git clone <repo-url>
cd <repo-dir>

# Setup virtual environment (Optional but recommended)
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

## Usage

### Add a task
```bash
python src/main.py add "Buy groceries"
```

### List tasks
```bash
python src/main.py list
```

### Complete a task
```bash
python src/main.py complete 1
```

### Delete a task
```bash
python src/main.py delete 1
```

## Data Location
Tasks are stored in `~/.todo-cli/tasks.json`.

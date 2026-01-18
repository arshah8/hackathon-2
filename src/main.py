#!/usr/bin/env python3
import sys
from pathlib import Path

# Add project root to sys.path so src imports work
# Assumes main.py is in src/ and we run it via `python src/main.py`
# root is parent of src
root_path = Path(__file__).resolve().parent.parent
if str(root_path) not in sys.path:
    sys.path.insert(0, str(root_path))

from src.cli.commands import run

if __name__ == "__main__":
    run()

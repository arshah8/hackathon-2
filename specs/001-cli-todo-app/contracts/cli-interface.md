# CLI Interface Contract

This document defines the interface commands, arguments, and outputs for the CLI application.

## 1. Add Task
- **Command**: `add <description>`
- **Args**:
  - `description` (Positional, String): Text content of the task.
- **Output**:
  - Success: `Added task [ID]: <description>`
  - Error (Empty): `Error: Description cannot be empty.`

## 2. List Tasks
- **Command**: `list [--status <status>]`
- **Args**:
  - `--status` (Optional, String): Filter by "pending" or "completed". Defaults to all.
- **Output**:
  - Valid: Table or list format
    ```text
    ID  Status     Description
    1   [ ]        Buy milk
    2   [x]        Walk dog
    ```
  - Empty: `No tasks found.`

## 3. Update Task
- **Command**: `update <id> <description>`
- **Args**:
  - `id` (Positional, Int): ID of task to update.
  - `description` (Positional, String): New text content.
- **Output**:
  - Success: `Updated task [ID]: <new description>`
  - Error: `Error: Task with ID <id> not found.`

## 4. Complete Task
- **Command**: `complete <id>`
- **Args**:
  - `id` (Positional, Int): ID of task to mark complete.
- **Output**:
  - Success: `Marked task [ID] as completed.`
  - Error: `Error: Task with ID <id> not found.`

## 5. Delete Task
- **Command**: `delete <id>`
- **Args**:
  - `id` (Positional, Int): ID of task to delete.
- **Output**:
  - Success: `Deleted task [ID].`
  - Error: `Error: Task with ID <id> not found.`

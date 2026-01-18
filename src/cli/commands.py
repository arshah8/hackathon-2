import argparse
import sys
from typing import List
from src.services.task_service import TaskService
from src.services.storage import StorageService
from src.config import DATA_FILE_PATH
from src.models.task import Task

def format_task_list(tasks: List[Task]) -> str:
    if not tasks:
        return "No tasks found."

    # ID width based on max id length, min 2
    # Status: [ ] or [x]
    # Description

    header = f"{'ID':<4} {'Status':<8} {'Description'}"
    lines = [header]
    for task in tasks:
        status_mark = "[x]" if task.status == "completed" else "[ ]"
        lines.append(f"{task.id:<4} {status_mark:<8} {task.description}")
    return "\n".join(lines)

def handle_add(service: TaskService, args):
    if not args.description:
        print("Error: Description cannot be empty.")
        sys.exit(1)

    task = service.add_task(args.description)
    print(f"Added task {task.id}: {task.description}")

def handle_list(service: TaskService, args):
    status = args.status # "pending" or "completed" or None
    tasks = service.list_tasks(status)
    print(format_task_list(tasks))

def handle_update(service: TaskService, args):
    task = service.update_task(args.id, args.description)
    if task:
        print(f"Updated task {task.id}: {task.description}")
    else:
        print(f"Error: Task with ID {args.id} not found.")
        sys.exit(1)

def handle_complete(service: TaskService, args):
    task = service.complete_task(args.id)
    if task:
        print(f"Marked task {task.id} as completed.")
    else:
        print(f"Error: Task with ID {args.id} not found.")
        sys.exit(1)

def handle_delete(service: TaskService, args):
    success = service.delete_task(args.id)
    if success:
        print(f"Deleted task {args.id}.")
    else:
        print(f"Error: Task with ID {args.id} not found.")
        sys.exit(1)

def run():
    parser = argparse.ArgumentParser(description="CLI Todo Application")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Add
    parser_add = subparsers.add_parser("add", help="Add a new task")
    parser_add.add_argument("description", type=str, help="Task description")

    # List
    parser_list = subparsers.add_parser("list", help="List all tasks")
    parser_list.add_argument("--status", type=str, choices=["pending", "completed"], help="Filter by status")

    # Update
    parser_update = subparsers.add_parser("update", help="Update a task")
    parser_update.add_argument("id", type=int, help="Task ID")
    parser_update.add_argument("description", type=str, help="New description")

    # Complete
    parser_complete = subparsers.add_parser("complete", help="Complete a task")
    parser_complete.add_argument("id", type=int, help="Task ID")

    # Delete
    parser_delete = subparsers.add_parser("delete", help="Delete a task")
    parser_delete.add_argument("id", type=int, help="Task ID")

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(1)

    # Wiring
    storage = StorageService(DATA_FILE_PATH)
    service = TaskService(storage)

    if args.command == "add":
        handle_add(service, args)
    elif args.command == "list":
        handle_list(service, args)
    elif args.command == "update":
        handle_update(service, args)
    elif args.command == "complete":
        handle_complete(service, args)
    elif args.command == "delete":
        handle_delete(service, args)

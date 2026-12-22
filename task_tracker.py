"""A lightweight task tracker that stores tasks in a local JSON file."""

import argparse
import json
from pathlib import Path
from typing import Any

DEFAULT_DATA_FILE = Path("tasks.json")


def _read_tasks(data_file: Path = DEFAULT_DATA_FILE) -> list[dict[str, Any]]:
    if not data_file.exists():
        return []
    try:
        data = json.loads(data_file.read_text(encoding="utf-8"))
    except json.JSONDecodeError as error:
        raise ValueError(f"Task file contains invalid JSON: {error}") from error
    if not isinstance(data, list):
        raise ValueError("Task file must contain a JSON list.")
    return data


def _write_tasks(tasks: list[dict[str, Any]],
                 data_file: Path = DEFAULT_DATA_FILE) -> None:
    data_file.write_text(
        json.dumps(tasks, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )


def add_task(description: str,
             data_file: Path = DEFAULT_DATA_FILE) -> dict[str, Any]:
    """Add a task and return it."""
    description = description.strip()
    if not description:
        raise ValueError("description cannot be empty")

    tasks = _read_tasks(data_file)
    next_id = max((task.get("id", 0) for task in tasks), default=0) + 1
    task = {"id": next_id, "description": description, "done": False}
    tasks.append(task)
    _write_tasks(tasks, data_file)
    return task


def list_tasks(data_file: Path = DEFAULT_DATA_FILE) -> list[dict[str, Any]]:
    """Return all saved tasks."""
    return _read_tasks(data_file)


def mark_done(task_id: int, data_file: Path = DEFAULT_DATA_FILE) -> bool:
    """Mark a task complete. Return False if the ID does not exist."""
    tasks = _read_tasks(data_file)
    for task in tasks:
        if task.get("id") == task_id:
            task["done"] = True
            _write_tasks(tasks, data_file)
            return True
    return False


def remove_task(task_id: int, data_file: Path = DEFAULT_DATA_FILE) -> bool:
    """Remove a task. Return False if the ID does not exist."""
    tasks = _read_tasks(data_file)
    remaining = [task for task in tasks if task.get("id") != task_id]
    if len(remaining) == len(tasks):
        return False
    _write_tasks(remaining, data_file)
    return True


def main() -> None:
    parser = argparse.ArgumentParser(description="Manage a simple local task list.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    add_parser = subparsers.add_parser("add", help="Add a task")
    add_parser.add_argument("description")

    subparsers.add_parser("list", help="List tasks")

    done_parser = subparsers.add_parser("done", help="Mark a task complete")
    done_parser.add_argument("task_id", type=int)

    remove_parser = subparsers.add_parser("remove", help="Remove a task")
    remove_parser.add_argument("task_id", type=int)

    args = parser.parse_args()

    try:
        if args.command == "add":
            task = add_task(args.description)
            print(f"Added task #{task['id']}: {task['description']}")
        elif args.command == "list":
            tasks = list_tasks()
            if not tasks:
                print("No tasks found.")
            for task in tasks:
                status = "Done" if task["done"] else "Pending"
                print(f"{task['id']}. [{status}] {task['description']}")
        elif args.command == "done":
            print("Task marked complete." if mark_done(args.task_id)
                  else "Task not found.")
        elif args.command == "remove":
            print("Task removed." if remove_task(args.task_id)
                  else "Task not found.")
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()

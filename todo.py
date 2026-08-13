"""
Simple CLI Task Manager
v1: add + list tasks, stored in a local JSON file
"""

import json
import os
import sys

DATA_FILE = "tasks.json"


def load_tasks():
    """Read tasks from the JSON file. Returns an empty list if the file doesn't exist yet."""
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as f:
        return json.load(f)


def save_tasks(tasks):
    """Write the tasks list back to the JSON file."""
    with open(DATA_FILE, "w") as f:
        json.dump(tasks, f, indent=2)


def add_task(description):
    tasks = load_tasks()
    tasks.append({"description": description, "done": False})
    save_tasks(tasks)
    print(f"Added: {description}")


def list_tasks():
    tasks = load_tasks()
    if not tasks:
        print("No tasks yet. Add one with: python todo.py add \"your task\"")
        return
    for i, task in enumerate(tasks, start=1):
        status = "x" if task["done"] else " "
        print(f"[{status}] {i}. {task['description']}")


def main():
    if len(sys.argv) < 2:
        print("Usage: python todo.py [add|list] ...")
        return

    command = sys.argv[1]

    if command == "add":
        if len(sys.argv) < 3:
            print("Please provide a task description.")
            return
        add_task(sys.argv[2])
    elif command == "list":
        list_tasks()
    else:
        print(f"Unknown command: {command}")


if __name__ == "__main__":
    main()

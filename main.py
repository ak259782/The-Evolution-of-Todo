import json
import os
from datetime import datetime

TODO_FILE = "todos.json"


def load_todos():
    """Load todos from JSON file."""
    if os.path.exists(TODO_FILE):
        with open(TODO_FILE, "r") as f:
            return json.load(f)
    return []


def save_todos(todos):
    """Save todos to JSON file."""
    with open(TODO_FILE, "w") as f:
        json.dump(todos, f, indent=2)


def add_todo(description):
    """Add a new todo item."""
    todos = load_todos()
    todo = {
        "id": len(todos) + 1,
        "description": description,
        "completed": False,
        "created_at": datetime.now().isoformat()
    }
    todos.append(todo)
    save_todos(todos)
    print(f"[+] Added: {description}")


def list_todos():
    """List all todo items."""
    todos = load_todos()
    if not todos:
        print("No todos found. Add one with: python main.py add <description>")
        return

    print("\nYour Todos:")
    print("-" * 50)
    for todo in todos:
        status = "[x]" if todo["completed"] else "[ ]"
        print(f"{status} [{todo['id']}] {todo['description']}")
    print("-" * 50)


def complete_todo(todo_id):
    """Mark a todo as completed."""
    todos = load_todos()
    for todo in todos:
        if todo["id"] == todo_id:
            todo["completed"] = True
            save_todos(todos)
            print(f"[x] Completed: {todo['description']}")
            return
    print(f"Todo with ID {todo_id} not found.")


def delete_todo(todo_id):
    """Delete a todo item."""
    todos = load_todos()
    for i, todo in enumerate(todos):
        if todo["id"] == todo_id:
            deleted = todos.pop(i)
            # Reassign IDs
            for j, t in enumerate(todos):
                t["id"] = j + 1
            save_todos(todos)
            print(f"[-] Deleted: {deleted['description']}")
            return
    print(f"Todo with ID {todo_id} not found.")


def main():
    import sys

    if len(sys.argv) < 2:
        print("Todo App - Usage:")
        print("  python main.py add <description>    - Add a new todo")
        print("  python main.py list                 - List all todos")
        print("  python main.py complete <id>        - Mark todo as completed")
        print("  python main.py delete <id>          - Delete a todo")
        return

    command = sys.argv[1].lower()

    if command == "add":
        if len(sys.argv) < 3:
            print("Error: Please provide a todo description")
            return
        description = " ".join(sys.argv[2:])
        add_todo(description)

    elif command == "list":
        list_todos()

    elif command == "complete":
        if len(sys.argv) < 3:
            print("Error: Please provide a todo ID")
            return
        try:
            todo_id = int(sys.argv[2])
            complete_todo(todo_id)
        except ValueError:
            print("Error: ID must be a number")

    elif command == "delete":
        if len(sys.argv) < 3:
            print("Error: Please provide a todo ID")
            return
        try:
            todo_id = int(sys.argv[2])
            delete_todo(todo_id)
        except ValueError:
            print("Error: ID must be a number")

    else:
        print(f"Unknown command: {command}")
        print("Valid commands: add, list, complete, delete")


if __name__ == "__main__":
    main()

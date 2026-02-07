"""
Main module for the In-Memory Todo CLI Application
Contains the interactive console loop and command parsing logic
"""
import sys
import os
from typing import Optional

# Add the src directory to the path so we can import modules
sys.path.insert(0, os.path.dirname(__file__))

from todo_manager import TodoManager


def display_help():
    """
    Display help information with available commands
    """
    print("\nAvailable commands:")
    print("  add                    - Add a new task")
    print("  list                   - List all tasks")
    print("  update <id>            - Update a task by ID")
    print("  delete <id>            - Delete a task by ID")
    print("  complete <id>          - Mark task as complete/incomplete")
    print("  done <id>              - Mark task as complete/incomplete")
    print("  search <keyword>       - Search tasks by keyword in title, description, or tags")
    print("  filter status <value>  - Filter tasks by status (completed, pending, all)")
    print("  filter priority <value> - Filter tasks by priority (high, medium, low, all)")
    print("  filter tag <tagname>   - Filter tasks by tag")
    print("  sort <criteria>        - Sort tasks by criteria (priority, alpha, created)")
    print("  help                   - Show this help message")
    print("  quit/exit              - Exit the application\n")


def get_user_input(prompt: str) -> str:
    """
    Get input from the user with a prompt

    Args:
        prompt (str): The prompt to display to the user

    Returns:
        str: The user's input
    """
    return input(prompt).strip()


def parse_command(user_input: str) -> tuple:
    """
    Parse the user's command and extract arguments

    Args:
        user_input (str): The raw user input

    Returns:
        tuple: A tuple containing the command and its arguments
    """
    parts = user_input.strip().lower().split()
    if not parts:
        return "", []

    command = parts[0]
    args = parts[1:] if len(parts) > 1 else []
    return command, args


def validate_task_id(task_id_str: str) -> Optional[int]:
    """
    Validate that the provided task ID is a valid integer

    Args:
        task_id_str (str): The task ID as a string

    Returns:
        int: The validated task ID, or None if invalid
    """
    try:
        task_id = int(task_id_str)
        return task_id
    except ValueError:
        return None


def get_priority_input() -> str:
    """
    Prompt user for priority input with validation

    Returns:
        str: Validated priority value ('high', 'medium', or 'low')
    """
    while True:
        priority = get_user_input("Enter task priority (high/medium/low, default: medium): ").lower()
        if priority in ['', 'high', 'medium', 'low']:
            return priority if priority else 'medium'
        else:
            print("Invalid priority. Please enter 'high', 'medium', 'low', or press Enter for default (medium).")


def get_tags_input() -> list[str]:
    """
    Prompt user for tags input

    Returns:
        list[str]: List of tags
    """
    tags_input = get_user_input("Enter tags (comma-separated, optional, press Enter to skip): ")
    if tags_input.strip():
        # Split by comma and strip whitespace from each tag
        tags = [tag.strip() for tag in tags_input.split(',') if tag.strip()]
        return tags
    else:
        return []


def main():
    """
    Main function with interactive console loop
    """
    print("Welcome to the In-Memory Todo CLI Application!")
    print("Type 'help' for available commands or 'quit' to exit.\n")

    todo_manager = TodoManager()

    while True:
        user_input = get_user_input("Enter command: ")
        command, args = parse_command(user_input)

        if command in ["quit", "exit"]:
            print("Goodbye!")
            sys.exit(0)

        elif command == "help":
            display_help()

        elif command == "add":
            # Add command: prompt for title, description, priority, and tags
            title = get_user_input("Enter task title: ")

            # Check if title is valid (not empty and contains non-whitespace)
            if not title or not title.strip():
                print("Error: Task title cannot be empty or contain only whitespace.")
                continue

            description = get_user_input("Enter task description (optional, press Enter to skip): ")
            description = description if description.strip() else None

            # Get priority and tags
            priority = get_priority_input()
            tags = get_tags_input()

            task = todo_manager.add_task(title, description, priority, tags)
            if task:
                print(f"Task '{task.title}' added successfully with ID {task.id}.\n")
            else:
                print("Error: Could not add task. Title cannot be empty or contain only whitespace.\n")

        elif command == "list":
            # List command: retrieve and display all tasks with proper formatting
            tasks = todo_manager.list_tasks()

            if not tasks:
                print("No tasks found.\n")
            else:
                print("\nYour tasks:")
                for task in tasks:
                    # Use the task's __str__ method which includes priority and tags
                    print(f"  {task}")
                print()

        elif command in ["update"]:
            # Update command: prompt for ID and new values
            if not args:
                print("Error: Please provide a task ID. Usage: update <id>")
                continue

            task_id = validate_task_id(args[0])
            if task_id is None:
                print(f"Error: Invalid task ID '{args[0]}'. Please provide a valid integer ID.")
                continue

            # Check if task exists
            task = todo_manager.get_task_by_id(task_id)
            if not task:
                print(f"Error: Task with ID {task_id} not found.")
                continue

            # Get new values
            print(f"Updating task ID {task_id}: '{task.title}'")
            new_title = get_user_input(f"Enter new title (current: '{task.title}', press Enter to keep current): ")
            new_desc = get_user_input(f"Enter new description (current: '{task.description or ''}', press Enter to keep current): ")
            
            # Ask for new priority
            print(f"Current priority: {task.priority}")
            new_priority = get_user_input("Enter new priority (high/medium/low, press Enter to keep current): ").lower()
            new_priority = new_priority if new_priority in ['high', 'medium', 'low'] else None
            
            # Ask for new tags
            print(f"Current tags: {', '.join(task.tags) if task.tags else 'None'}")
            new_tags_input = get_user_input("Enter new tags (comma-separated, press Enter to keep current): ")
            new_tags = [tag.strip() for tag in new_tags_input.split(',') if tag.strip()] if new_tags_input.strip() else None

            # Prepare update values (use existing if empty input)
            update_title = new_title if new_title.strip() else None
            update_desc = new_desc if new_desc.strip() else None

            if todo_manager.update_task(task_id, update_title, update_desc, new_priority, new_tags):
                print(f"Task ID {task_id} updated successfully.\n")
            else:
                print(f"Error: Could not update task ID {task_id}.\n")

        elif command in ["delete"]:
            # Delete command: prompt for ID
            if not args:
                print("Error: Please provide a task ID. Usage: delete <id>")
                continue

            task_id = validate_task_id(args[0])
            if task_id is None:
                print(f"Error: Invalid task ID '{args[0]}'. Please provide a valid integer ID.")
                continue

            if todo_manager.delete_task(task_id):
                print(f"Task ID {task_id} deleted successfully.\n")
            else:
                print(f"Error: Task with ID {task_id} not found.\n")

        elif command in ["complete", "done"]:
            # Complete/done command: prompt for ID
            if not args:
                print(f"Error: Please provide a task ID. Usage: {command} <id>")
                continue

            task_id = validate_task_id(args[0])
            if task_id is None:
                print(f"Error: Invalid task ID '{args[0]}'. Please provide a valid integer ID.")
                continue

            if todo_manager.toggle_completion(task_id):
                task = todo_manager.get_task_by_id(task_id)
                status = "completed" if task.completed else "incomplete"
                print(f"Task ID {task_id} marked as {status}.\n")
            else:
                print(f"Error: Task with ID {task_id} not found.\n")

        elif command == "search":
            # Search command: search tasks by keyword
            if not args:
                print("Error: Please provide a keyword to search for. Usage: search <keyword>")
                continue

            keyword = ' '.join(args)
            matching_tasks = todo_manager.search_by_keyword(keyword)

            if not matching_tasks:
                print(f"No tasks found matching '{keyword}'.\n")
            else:
                print(f"\nTasks matching '{keyword}':")
                for task in matching_tasks:
                    print(f"  {task}")
                print()

        elif command == "filter":
            # Filter command: filter tasks by status, priority, or tag
            if len(args) < 2:
                print("Error: Please provide filter type and value. Usage: filter <type> <value>")
                print("  Types: status, priority, tag")
                print("  Values for status: completed, pending, all")
                print("  Values for priority: high, medium, low, all")
                print("  Value for tag: tagname")
                continue

            filter_type = args[0].lower()
            filter_value = args[1].lower()

            if filter_type == "status":
                filtered_tasks = todo_manager.filter_by_status(filter_value)
            elif filter_type == "priority":
                filtered_tasks = todo_manager.filter_by_priority(filter_value)
            elif filter_type == "tag":
                filtered_tasks = todo_manager.filter_by_tag(filter_value)
            else:
                print(f"Error: Invalid filter type '{filter_type}'. Use 'status', 'priority', or 'tag'.")
                continue

            if not filtered_tasks:
                print(f"No tasks found with {filter_type} = {filter_value}.\n")
            else:
                print(f"\nTasks with {filter_type} = {filter_value}:")
                for task in filtered_tasks:
                    print(f"  {task}")
                print()

        elif command == "sort":
            # Sort command: sort tasks by criteria
            if not args:
                print("Error: Please provide sort criteria. Usage: sort <criteria>")
                print("  Criteria: priority, alpha, created")
                continue

            criteria = args[0].lower()
            sorted_tasks = todo_manager.sort_by_criteria(criteria)

            if not sorted_tasks:
                print("No tasks to display.\n")
            else:
                print(f"\nTasks sorted by {criteria}:")
                for task in sorted_tasks:
                    print(f"  {task}")
                print()

        else:
            # Unknown command
            print(f"Unknown command: '{command}'. Type 'help' for available commands.\n")


if __name__ == "__main__":
    main()
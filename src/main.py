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
            # Add command: prompt for title and description
            title = get_user_input("Enter task title: ")
            
            # Check if title is valid (not empty and contains non-whitespace)
            if not title or not title.strip():
                print("Error: Task title cannot be empty or contain only whitespace.")
                continue
            
            description = get_user_input("Enter task description (optional, press Enter to skip): ")
            description = description if description.strip() else None
            
            task = todo_manager.add_task(title, description)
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
                    status = "[✓]" if task.completed else "[ ]"
                    desc = task.description if task.description else ""
                    
                    # Truncate description to 50 characters if too long
                    if len(desc) > 50:
                        desc = desc[:47] + "..."
                    
                    print(f"  {task.id}. {status} {task.title} - {desc}")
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
            
            # Get new title and description
            print(f"Updating task ID {task_id}: '{task.title}'")
            new_title = get_user_input(f"Enter new title (current: '{task.title}', press Enter to keep current): ")
            new_desc = get_user_input(f"Enter new description (current: '{task.description or ''}', press Enter to keep current): ")
            
            # Prepare update values (use existing if empty input)
            update_title = new_title if new_title.strip() else None
            update_desc = new_desc if new_desc.strip() else None
            
            if todo_manager.update_task(task_id, update_title, update_desc):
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
        
        else:
            # Unknown command
            print(f"Unknown command: '{command}'. Type 'help' for available commands.\n")


if __name__ == "__main__":
    main()
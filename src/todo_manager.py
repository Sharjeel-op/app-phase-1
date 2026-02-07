"""
TodoManager class for the In-Memory Todo CLI Application
Manages the collection of tasks with methods for CRUD operations
"""
from typing import List, Optional
import os
import sys

# Add the src directory to the path so we can import modules
sys.path.insert(0, os.path.dirname(__file__))

from task import Task


class TodoManager:
    # ANSI color codes for priority display
    HIGH_PRIORITY_COLOR = '\033[91m'    # Red
    MEDIUM_PRIORITY_COLOR = '\033[93m'  # Yellow
    LOW_PRIORITY_COLOR = '\033[92m'     # Green
    RESET_COLOR = '\033[0m'             # Reset to default
    """
    Manages the collection of tasks with methods for CRUD operations
    """

    def __init__(self):
        """
        Initialize the TodoManager with an empty task list and ID counter
        """
        self.tasks: List[Task] = []
        self.next_id: int = 1

    def add_task(self, title: str, description: Optional[str] = None, priority: str = 'medium', tags: Optional[list[str]] = None) -> Optional[Task]:
        """
        Add a new task with validation

        Args:
            title (str): Title of the task (required)
            description (str, optional): Description of the task
            priority (str): Priority level of the task (default: 'medium')
            tags (list[str], optional): List of tags for the task (default: [])

        Returns:
            Task: The newly created task, or None if validation fails
        """
        # Validate that title is not empty and contains at least one non-whitespace character
        if not title or not title.strip():
            return None

        # Create the task with the next available ID
        task = Task(task_id=self.next_id, title=title.strip(), description=description, priority=priority, tags=tags)
        self.tasks.append(task)
        self.next_id += 1
        return task

    def list_tasks(self) -> List[Task]:
        """
        Get all tasks

        Returns:
            List[Task]: List of all tasks
        """
        return self.tasks

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """
        Get a task by its ID

        Args:
            task_id (int): ID of the task to retrieve

        Returns:
            Task: The task with the given ID, or None if not found
        """
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None

    def update_task(self, task_id: int, new_title: Optional[str] = None, new_description: Optional[str] = None, 
                    new_priority: Optional[str] = None, new_tags: Optional[list[str]] = None) -> bool:
        """
        Update an existing task

        Args:
            task_id (int): ID of the task to update
            new_title (str, optional): New title for the task
            new_description (str, optional): New description for the task
            new_priority (str, optional): New priority for the task
            new_tags (list[str], optional): New tags for the task

        Returns:
            bool: True if the task was updated, False if not found
        """
        task = self.get_task_by_id(task_id)
        if not task:
            return False

        # Update title if provided
        if new_title is not None:
            task.title = new_title.strip() if new_title.strip() else task.title

        # Update description if provided
        if new_description is not None:
            task.description = new_description

        # Update priority if provided
        if new_priority is not None:
            task.priority = task._validate_priority(new_priority)

        # Update tags if provided
        if new_tags is not None:
            task.tags = new_tags

        return True

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID

        Args:
            task_id (int): ID of the task to delete

        Returns:
            bool: True if the task was deleted, False if not found
        """
        task = self.get_task_by_id(task_id)
        if not task:
            return False

        self.tasks.remove(task)
        return True

    def toggle_completion(self, task_id: int) -> bool:
        """
        Toggle the completion status of a task

        Args:
            task_id (int): ID of the task to toggle

        Returns:
            bool: True if the task status was toggled, False if not found
        """
        task = self.get_task_by_id(task_id)
        if not task:
            return False

        task.completed = not task.completed
        return True

    def search_by_keyword(self, keyword: str) -> List[Task]:
        """
        Search tasks by keyword in title, description, or tags

        Args:
            keyword (str): Keyword to search for (case-insensitive)

        Returns:
            List[Task]: List of tasks containing the keyword
        """
        keyword_lower = keyword.lower()
        matching_tasks = []
        
        for task in self.tasks:
            # Check title and description
            if keyword_lower in task.title.lower() or \
               (task.description and keyword_lower in task.description.lower()):
                matching_tasks.append(task)
            # Check tags
            elif any(keyword_lower in tag.lower() for tag in task.tags):
                matching_tasks.append(task)
        
        return matching_tasks

    def filter_by_status(self, status: str) -> List[Task]:
        """
        Filter tasks by completion status

        Args:
            status (str): Status to filter by ('completed', 'pending', 'all')

        Returns:
            List[Task]: List of tasks matching the status
        """
        if status.lower() == 'completed':
            return [task for task in self.tasks if task.completed]
        elif status.lower() == 'pending':
            return [task for task in self.tasks if not task.completed]
        else:  # 'all' or any other value
            return self.tasks

    def filter_by_priority(self, priority: str) -> List[Task]:
        """
        Filter tasks by priority

        Args:
            priority (str): Priority to filter by ('high', 'medium', 'low', 'all')

        Returns:
            List[Task]: List of tasks matching the priority
        """
        if priority.lower() == 'all':
            return self.tasks
        else:
            return [task for task in self.tasks if task.priority == priority.lower()]

    def filter_by_tag(self, tag: str) -> List[Task]:
        """
        Filter tasks by tag

        Args:
            tag (str): Tag to filter by

        Returns:
            List[Task]: List of tasks containing the specified tag
        """
        return [task for task in self.tasks if tag in task.tags]

    def sort_by_criteria(self, criteria: str) -> List[Task]:
        """
        Sort tasks by specified criteria

        Args:
            criteria (str): Criteria to sort by ('priority', 'alpha', 'created')

        Returns:
            List[Task]: List of tasks sorted by the specified criteria
        """
        if criteria.lower() == 'priority':
            # Define priority order: high, medium, low
            priority_order = {'high': 0, 'medium': 1, 'low': 2}
            return sorted(self.tasks, key=lambda task: priority_order.get(task.priority, 3))
        elif criteria.lower() == 'alpha':
            return sorted(self.tasks, key=lambda task: task.title.lower())
        elif criteria.lower() == 'created':
            # Sort by ID (which represents creation order)
            return sorted(self.tasks, key=lambda task: task.id)
        else:
            # Default to original order if criteria is not recognized
            return self.tasks
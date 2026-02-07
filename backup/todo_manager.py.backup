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
    """
    Manages the collection of tasks with methods for CRUD operations
    """
    
    def __init__(self):
        """
        Initialize the TodoManager with an empty task list and ID counter
        """
        self.tasks: List[Task] = []
        self.next_id: int = 1
    
    def add_task(self, title: str, description: Optional[str] = None) -> Optional[Task]:
        """
        Add a new task with validation
        
        Args:
            title (str): Title of the task (required)
            description (str, optional): Description of the task
            
        Returns:
            Task: The newly created task, or None if validation fails
        """
        # Validate that title is not empty and contains at least one non-whitespace character
        if not title or not title.strip():
            return None
        
        # Create the task with the next available ID
        task = Task(task_id=self.next_id, title=title.strip(), description=description)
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
    
    def update_task(self, task_id: int, new_title: Optional[str] = None, new_description: Optional[str] = None) -> bool:
        """
        Update an existing task
        
        Args:
            task_id (int): ID of the task to update
            new_title (str, optional): New title for the task
            new_description (str, optional): New description for the task
            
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
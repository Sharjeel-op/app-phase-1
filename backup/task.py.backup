"""
Task class for the In-Memory Todo CLI Application
Defines the data model for a single todo item
"""
from typing import Optional


class Task:
    """
    Represents a single todo item with ID, title, description, and completion status
    """
    
    def __init__(self, task_id: int, title: str, description: Optional[str] = None, completed: bool = False):
        """
        Initialize a Task instance
        
        Args:
            task_id (int): Unique identifier for the task
            title (str): Title of the task (required)
            description (str, optional): Description of the task
            completed (bool): Completion status of the task (default: False)
        """
        self.id = task_id
        self.title = title
        self.description = description
        self.completed = completed
    
    def __str__(self) -> str:
        """
        String representation of the task for display
        
        Returns:
            str: Formatted string representation of the task
        """
        status = "[✓]" if self.completed else "[ ]"
        desc = self.description if self.description else ""
        # Truncate description to 50 characters if too long
        if len(desc) > 50:
            desc = desc[:47] + "..."
        
        return f"{self.id}. {status} {self.title} - {desc}"
    
    def __repr__(self) -> str:
        """
        Developer representation of the task
        
        Returns:
            str: Detailed string representation of the task
        """
        return f"Task(id={self.id}, title='{self.title}', description='{self.description}', completed={self.completed})"
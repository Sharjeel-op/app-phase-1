"""
Task class for the In-Memory Todo CLI Application
Defines the data model for a single todo item
"""
from typing import Optional


class Task:
    # ANSI color codes for priority display
    HIGH_PRIORITY_COLOR = '\033[91m'    # Red
    MEDIUM_PRIORITY_COLOR = '\033[93m'  # Yellow
    LOW_PRIORITY_COLOR = '\033[92m'     # Green
    RESET_COLOR = '\033[0m'             # Reset to default
    
    """
    Represents a single todo item with ID, title, description, and completion status
    """

    def __init__(self, task_id: int, title: str, description: Optional[str] = None, completed: bool = False, 
                 priority: str = 'medium', tags: Optional[list[str]] = None):
        """
        Initialize a Task instance

        Args:
            task_id (int): Unique identifier for the task
            title (str): Title of the task (required)
            description (str, optional): Description of the task
            completed (bool): Completion status of the task (default: False)
            priority (str): Priority level of the task (default: 'medium')
            tags (list[str], optional): List of tags for the task (default: [])
        """
        self.id = task_id
        self.title = title
        self.description = description
        self.completed = completed
        self.priority = self._validate_priority(priority)
        self.tags = tags if tags is not None else []
    
    def _validate_priority(self, priority: str) -> str:
        """
        Validates that the priority is one of the allowed values: 'high', 'medium', 'low'

        Args:
            priority (str): The priority value to validate

        Returns:
            str: Validated priority value (defaults to 'medium' if invalid)
        """
        valid_priorities = {'high', 'medium', 'low'}
        if priority.lower() not in valid_priorities:
            return 'medium'  # Default to medium if invalid
        return priority.lower()
    
    def get_priority_color(self) -> str:
        """
        Returns the ANSI color code for the task's priority
        
        Returns:
            str: ANSI color code for the priority
        """
        if self.priority == 'high':
            return self.HIGH_PRIORITY_COLOR
        elif self.priority == 'medium':
            return self.MEDIUM_PRIORITY_COLOR
        else:  # low
            return self.LOW_PRIORITY_COLOR
    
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
        
        # Format priority with ANSI color
        priority_color = self.get_priority_color()
        priority_indicator = f"{priority_color}[{self.priority.upper()[0]}]{self.RESET_COLOR}"
        tags_display = " ".join([f"#{tag}" for tag in self.tags]) if self.tags else ""
        
        if tags_display:
            return f"{self.id}. {status} {priority_indicator} {self.title} - {desc} {tags_display}"
        else:
            return f"{self.id}. {status} {priority_indicator} {self.title} - {desc}"
    
    def __repr__(self) -> str:
        """
        Developer representation of the task
        
        Returns:
            str: Detailed string representation of the task
        """
        return f"Task(id={self.id}, title='{self.title}', description='{self.description}', completed={self.completed})"
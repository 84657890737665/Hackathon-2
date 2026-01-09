"""
Todo entity model representing a single task in the system.
"""

from dataclasses import dataclass
from enum import Enum
from typing import Optional


class TodoStatus(Enum):
    """Enumeration of possible todo statuses."""
    PENDING = "pending"
    COMPLETE = "complete"


@dataclass
class Todo:
    """
    Represents a single todo item with properties: ID, title, description, and status.
    
    Attributes:
        id (int): Unique identifier for the todo item
        title (str): Title/description of the todo item
        status (TodoStatus): Current status of the todo item (pending or complete)
        description (Optional[str]): Detailed description of the todo item
    """
    
    id: int
    title: str
    status: TodoStatus = TodoStatus.PENDING
    description: Optional[str] = None
    
    def __post_init__(self):
        """Validate the todo item after initialization."""
        if not self.title.strip():
            raise ValueError("Title cannot be empty")
        
        if not isinstance(self.status, TodoStatus):
            raise ValueError(f"Status must be a TodoStatus enum value, got {type(self.status)}")
    
    @property
    def is_complete(self) -> bool:
        """Check if the todo item is complete."""
        return self.status == TodoStatus.COMPLETE
    
    def mark_complete(self) -> None:
        """Mark the todo item as complete."""
        self.status = TodoStatus.COMPLETE
    
    def update_title(self, new_title: str) -> None:
        """Update the title of the todo item."""
        if not new_title.strip():
            raise ValueError("Title cannot be empty")
        self.title = new_title.strip()
    
    def update_description(self, new_description: Optional[str]) -> None:
        """Update the description of the todo item."""
        self.description = new_description
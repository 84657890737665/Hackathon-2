"""
Todo service containing business logic for todo operations.
"""

from typing import List, Optional
from src.models.todo import Todo, TodoStatus
from src.store.todo_store import TodoStore
from src.store.id_generator import IDGenerator


class TodoService:
    """
    Service layer containing business logic for todo operations.
    """
    
    def __init__(self, store: TodoStore, id_generator: IDGenerator):
        """
        Initialize the todo service.
        
        Args:
            store (TodoStore): The todo storage implementation
            id_generator (IDGenerator): The ID generation mechanism
        """
        self.store = store
        self.id_generator = id_generator
    
    def add_todo(self, title: str, description: Optional[str] = None) -> Todo:
        """
        Add a new todo item.
        
        Args:
            title (str): The title of the new todo item
            description (Optional[str]): The description of the new todo item
            
        Returns:
            Todo: The created todo item
            
        Raises:
            ValueError: If the title is empty
        """
        if not title.strip():
            raise ValueError("Title cannot be empty")
        
        new_id = self.id_generator.generate_next_id()
        todo = Todo(id=new_id, title=title.strip(), description=description)
        return self.store.add_todo(todo)
    
    def get_todo_by_id(self, todo_id: int) -> Optional[Todo]:
        """
        Get a todo item by its ID.
        
        Args:
            todo_id (int): The ID of the todo item to retrieve
            
        Returns:
            Optional[Todo]: The todo item if found, None otherwise
        """
        return self.store.get_todo_by_id(todo_id)
    
    def get_all_todos(self) -> List[Todo]:
        """
        Get all todo items.
        
        Returns:
            List[Todo]: A list of all todo items
        """
        return self.store.get_all_todos()
    
    def get_todos_by_status(self, status: TodoStatus) -> List[Todo]:
        """
        Get all todo items with a specific status.
        
        Args:
            status (TodoStatus): The status to filter by
            
        Returns:
            List[Todo]: A list of todo items with the specified status
        """
        return self.store.get_todos_by_status(status)
    
    def update_todo(self, todo_id: int, title: Optional[str] = None, 
                   description: Optional[str] = None) -> Optional[Todo]:
        """
        Update an existing todo item.
        
        Args:
            todo_id (int): The ID of the todo item to update
            title (Optional[str]): The new title (if provided)
            description (Optional[str]): The new description (if provided)
            
        Returns:
            Optional[Todo]: The updated todo item if it existed, None otherwise
            
        Raises:
            ValueError: If the new title is empty
        """
        existing_todo = self.store.get_todo_by_id(todo_id)
        if not existing_todo:
            return None
        
        # Update the todo with new values if provided
        if title is not None:
            if not title.strip():
                raise ValueError("Title cannot be empty")
            existing_todo.update_title(title)
        
        if description is not None:
            existing_todo.update_description(description)
        
        return self.store.update_todo(existing_todo)
    
    def mark_complete(self, todo_id: int) -> Optional[Todo]:
        """
        Mark a todo item as complete.
        
        Args:
            todo_id (int): The ID of the todo item to mark as complete
            
        Returns:
            Optional[Todo]: The updated todo item if it existed, None otherwise
        """
        existing_todo = self.store.get_todo_by_id(todo_id)
        if not existing_todo:
            return None
        
        existing_todo.mark_complete()
        return self.store.update_todo(existing_todo)
    
    def delete_todo(self, todo_id: int) -> bool:
        """
        Delete a todo item.
        
        Args:
            todo_id (int): The ID of the todo item to delete
            
        Returns:
            bool: True if the item was deleted, False if it didn't exist
        """
        return self.store.delete_todo(todo_id)
    
    def exists(self, todo_id: int) -> bool:
        """
        Check if a todo item with the given ID exists.
        
        Args:
            todo_id (int): The ID to check
            
        Returns:
            bool: True if the item exists, False otherwise
        """
        return self.store.exists(todo_id)
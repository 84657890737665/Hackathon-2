"""
In-memory storage for todo items using Python data structures.
"""

from typing import Dict, List, Optional
from src.models.todo import Todo, TodoStatus


class TodoStore:
    """
    In-memory storage for todo items using a dictionary structure.
    Keys are todo IDs and values are Todo entities.
    """
    
    def __init__(self):
        """Initialize the in-memory store."""
        self._todos: Dict[int, Todo] = {}
    
    def add_todo(self, todo: Todo) -> Todo:
        """
        Add a new todo item to the store.
        
        Args:
            todo (Todo): The todo item to add
            
        Returns:
            Todo: The added todo item
        """
        self._todos[todo.id] = todo
        return todo
    
    def get_todo_by_id(self, todo_id: int) -> Optional[Todo]:
        """
        Retrieve a todo item by its ID.
        
        Args:
            todo_id (int): The ID of the todo item to retrieve
            
        Returns:
            Optional[Todo]: The todo item if found, None otherwise
        """
        return self._todos.get(todo_id)
    
    def update_todo(self, todo: Todo) -> Optional[Todo]:
        """
        Update an existing todo item in the store.
        
        Args:
            todo (Todo): The updated todo item
            
        Returns:
            Optional[Todo]: The updated todo item if it existed, None otherwise
        """
        if todo.id not in self._todos:
            return None
        
        self._todos[todo.id] = todo
        return todo
    
    def delete_todo(self, todo_id: int) -> bool:
        """
        Delete a todo item from the store by its ID.
        
        Args:
            todo_id (int): The ID of the todo item to delete
            
        Returns:
            bool: True if the item was deleted, False if it didn't exist
        """
        if todo_id in self._todos:
            del self._todos[todo_id]
            return True
        return False
    
    def get_all_todos(self) -> List[Todo]:
        """
        Retrieve all todo items from the store.
        
        Returns:
            List[Todo]: A list of all todo items
        """
        return list(self._todos.values())
    
    def get_todos_by_status(self, status: TodoStatus) -> List[Todo]:
        """
        Retrieve all todo items with a specific status.
        
        Args:
            status (TodoStatus): The status to filter by
            
        Returns:
            List[Todo]: A list of todo items with the specified status
        """
        return [todo for todo in self._todos.values() if todo.status == status]
    
    def clear_all(self) -> None:
        """Clear all todo items from the store."""
        self._todos.clear()
    
    def exists(self, todo_id: int) -> bool:
        """
        Check if a todo item with the given ID exists.
        
        Args:
            todo_id (int): The ID to check
            
        Returns:
            bool: True if the item exists, False otherwise
        """
        return todo_id in self._todos
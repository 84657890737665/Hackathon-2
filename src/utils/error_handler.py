"""
Error handling utilities for the todo application.
"""


class TodoError(Exception):
    """
    Base exception class for todo-related errors.
    """
    pass


class TodoNotFoundError(TodoError):
    """
    Exception raised when a todo item is not found.
    """
    def __init__(self, todo_id: int):
        self.todo_id = todo_id
        super().__init__(f"Todo with ID {todo_id} does not exist")


class InvalidTodoDataError(TodoError):
    """
    Exception raised when invalid data is provided for a todo item.
    """
    def __init__(self, message: str):
        super().__init__(message)


def handle_error(error: Exception) -> str:
    """
    Format an error message for display to the user.
    
    Args:
        error (Exception): The error to handle
        
    Returns:
        str: The formatted error message
    """
    if isinstance(error, TodoNotFoundError):
        return str(error)
    elif isinstance(error, InvalidTodoDataError):
        return f"Invalid data: {error}"
    elif isinstance(error, ValueError):
        return f"Value error: {error}"
    else:
        return f"An unexpected error occurred: {error}"
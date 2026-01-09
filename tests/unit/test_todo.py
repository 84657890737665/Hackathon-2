"""
Unit tests for the Todo class.
"""

import pytest
from src.models.todo import Todo, TodoStatus


class TestTodo:
    """Test cases for the Todo class."""
    
    def test_todo_creation_with_valid_data(self):
        """Test that Todo can be created with valid data."""
        todo = Todo(id=1, title="Test todo", status=TodoStatus.PENDING, description="Test description")
        
        assert todo.id == 1
        assert todo.title == "Test todo"
        assert todo.status == TodoStatus.PENDING
        assert todo.description == "Test description"
        assert not todo.is_complete
    
    def test_todo_creation_with_defaults(self):
        """Test that Todo can be created with default values."""
        todo = Todo(id=1, title="Test todo")
        
        assert todo.id == 1
        assert todo.title == "Test todo"
        assert todo.status == TodoStatus.PENDING
        assert todo.description is None
        assert not todo.is_complete
    
    def test_todo_creation_with_empty_title_raises_error(self):
        """Test that creating a Todo with empty title raises ValueError."""
        with pytest.raises(ValueError, match="Title cannot be empty"):
            Todo(id=1, title="")
        
        with pytest.raises(ValueError, match="Title cannot be empty"):
            Todo(id=1, title="   ")
    
    def test_todo_creation_with_invalid_status_raises_error(self):
        """Test that creating a Todo with invalid status raises ValueError."""
        with pytest.raises(ValueError, match="Status must be a TodoStatus enum value"):
            Todo(id=1, title="Test todo", status="invalid_status")
    
    def test_mark_complete_changes_status(self):
        """Test that mark_complete method changes status to COMPLETE."""
        todo = Todo(id=1, title="Test todo", status=TodoStatus.PENDING)
        
        assert not todo.is_complete
        assert todo.status == TodoStatus.PENDING
        
        todo.mark_complete()
        
        assert todo.is_complete
        assert todo.status == TodoStatus.COMPLETE
    
    def test_update_title_updates_title_correctly(self):
        """Test that update_title method updates the title correctly."""
        todo = Todo(id=1, title="Original title")
        new_title = "Updated title"
        
        todo.update_title(new_title)
        
        assert todo.title == new_title
    
    def test_update_title_with_empty_string_raises_error(self):
        """Test that update_title with empty string raises ValueError."""
        todo = Todo(id=1, title="Original title")
        
        with pytest.raises(ValueError, match="Title cannot be empty"):
            todo.update_title("")
        
        with pytest.raises(ValueError, match="Title cannot be empty"):
            todo.update_title("   ")
    
    def test_update_description_updates_description_correctly(self):
        """Test that update_description method updates the description correctly."""
        todo = Todo(id=1, title="Test todo", description="Original description")
        new_description = "Updated description"
        
        todo.update_description(new_description)
        
        assert todo.description == new_description
    
    def test_update_description_with_none_clears_description(self):
        """Test that update_description with None clears the description."""
        todo = Todo(id=1, title="Test todo", description="Original description")
        
        todo.update_description(None)
        
        assert todo.description is None
    
    def test_is_complete_property_returns_correct_value(self):
        """Test that is_complete property returns correct value based on status."""
        pending_todo = Todo(id=1, title="Pending todo", status=TodoStatus.PENDING)
        complete_todo = Todo(id=2, title="Complete todo", status=TodoStatus.COMPLETE)
        
        assert not pending_todo.is_complete
        assert complete_todo.is_complete
"""
Unit tests for the TodoService class.
"""

import pytest
from src.models.todo import Todo, TodoStatus
from src.store.todo_store import TodoStore
from src.store.id_generator import IDGenerator
from src.services.todo_service import TodoService


class TestTodoService:
    """Test cases for the TodoService class."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.store = TodoStore()
        self.id_generator = IDGenerator()
        self.service = TodoService(self.store, self.id_generator)
    
    def test_add_todo_creates_new_item(self):
        """Test that adding a todo creates a new item with correct properties."""
        title = "Test todo"
        description = "Test description"
        
        todo = self.service.add_todo(title, description)
        
        assert todo.id == 1
        assert todo.title == title
        assert todo.status == TodoStatus.PENDING
        assert todo.description == description
        assert not todo.is_complete
    
    def test_add_todo_with_empty_title_raises_error(self):
        """Test that adding a todo with empty title raises ValueError."""
        with pytest.raises(ValueError, match="Title cannot be empty"):
            self.service.add_todo("")
        
        with pytest.raises(ValueError, match="Title cannot be empty"):
            self.service.add_todo("   ")
    
    def test_get_todo_by_id_returns_correct_item(self):
        """Test that getting a todo by ID returns the correct item."""
        added_todo = self.service.add_todo("Test todo")
        
        retrieved_todo = self.service.get_todo_by_id(added_todo.id)
        
        assert retrieved_todo is not None
        assert retrieved_todo.id == added_todo.id
        assert retrieved_todo.title == added_todo.title
        assert retrieved_todo.status == added_todo.status
    
    def test_get_todo_by_id_returns_none_for_nonexistent_id(self):
        """Test that getting a todo by non-existent ID returns None."""
        result = self.service.get_todo_by_id(999)
        
        assert result is None
    
    def test_get_all_todos_returns_all_items(self):
        """Test that getting all todos returns all items."""
        todo1 = self.service.add_todo("First todo")
        todo2 = self.service.add_todo("Second todo")
        
        all_todos = self.service.get_all_todos()
        
        assert len(all_todos) == 2
        todo_ids = [todo.id for todo in all_todos]
        assert todo1.id in todo_ids
        assert todo2.id in todo_ids
    
    def test_get_todos_by_status_filters_correctly(self):
        """Test that getting todos by status filters correctly."""
        pending_todo = self.service.add_todo("Pending todo")
        completed_todo = self.service.add_todo("Completed todo")
        self.service.mark_complete(completed_todo.id)
        
        pending_todos = self.service.get_todos_by_status(TodoStatus.PENDING)
        complete_todos = self.service.get_todos_by_status(TodoStatus.COMPLETE)
        
        assert len(pending_todos) == 1
        assert pending_todos[0].id == pending_todo.id
        assert len(complete_todos) == 1
        assert complete_todos[0].id == completed_todo.id
    
    def test_update_todo_updates_title_correctly(self):
        """Test that updating a todo updates the title correctly."""
        original_todo = self.service.add_todo("Original title")
        new_title = "Updated title"
        
        updated_todo = self.service.update_todo(original_todo.id, title=new_title)
        
        assert updated_todo is not None
        assert updated_todo.id == original_todo.id
        assert updated_todo.title == new_title
        assert updated_todo.description == original_todo.description
    
    def test_update_todo_updates_description_correctly(self):
        """Test that updating a todo updates the description correctly."""
        original_todo = self.service.add_todo("Title", "Original description")
        new_description = "Updated description"
        
        updated_todo = self.service.update_todo(original_todo.id, description=new_description)
        
        assert updated_todo is not None
        assert updated_todo.id == original_todo.id
        assert updated_todo.title == original_todo.title
        assert updated_todo.description == new_description
    
    def test_update_todo_with_empty_title_raises_error(self):
        """Test that updating a todo with empty title raises ValueError."""
        original_todo = self.service.add_todo("Original title")
        
        with pytest.raises(ValueError, match="Title cannot be empty"):
            self.service.update_todo(original_todo.id, title="")
        
        with pytest.raises(ValueError, match="Title cannot be empty"):
            self.service.update_todo(original_todo.id, title="   ")
    
    def test_update_todo_returns_none_for_nonexistent_id(self):
        """Test that updating a non-existent todo returns None."""
        result = self.service.update_todo(999, title="New title")
        
        assert result is None
    
    def test_mark_complete_changes_status(self):
        """Test that marking a todo as complete changes its status."""
        todo = self.service.add_todo("Test todo")
        
        assert not todo.is_complete
        
        updated_todo = self.service.mark_complete(todo.id)
        
        assert updated_todo is not None
        assert updated_todo.is_complete
        assert updated_todo.status == TodoStatus.COMPLETE
    
    def test_mark_complete_returns_none_for_nonexistent_id(self):
        """Test that marking a non-existent todo as complete returns None."""
        result = self.service.mark_complete(999)
        
        assert result is None
    
    def test_delete_todo_removes_item(self):
        """Test that deleting a todo removes it from the store."""
        todo = self.service.add_todo("Test todo")
        
        assert self.service.exists(todo.id)
        
        result = self.service.delete_todo(todo.id)
        
        assert result
        assert not self.service.exists(todo.id)
    
    def test_delete_todo_returns_false_for_nonexistent_id(self):
        """Test that deleting a non-existent todo returns False."""
        result = self.service.delete_todo(999)
        
        assert not result
    
    def test_exists_returns_correct_boolean(self):
        """Test that exists method returns correct boolean values."""
        todo = self.service.add_todo("Test todo")
        
        assert self.service.exists(todo.id)
        assert not self.service.exists(999)
"""
Unit tests for the TodoStore class.
"""

import pytest
from src.models.todo import Todo, TodoStatus
from src.store.todo_store import TodoStore


class TestTodoStore:
    """Test cases for the TodoStore class."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.store = TodoStore()
    
    def test_add_todo_adds_item_to_store(self):
        """Test that add_todo adds an item to the store."""
        todo = Todo(id=1, title="Test todo")
        
        result = self.store.add_todo(todo)
        
        assert result == todo
        assert self.store.get_todo_by_id(1) == todo
    
    def test_get_todo_by_id_returns_correct_item(self):
        """Test that get_todo_by_id returns the correct item."""
        todo = Todo(id=1, title="Test todo")
        self.store.add_todo(todo)
        
        result = self.store.get_todo_by_id(1)
        
        assert result == todo
    
    def test_get_todo_by_id_returns_none_for_nonexistent_id(self):
        """Test that get_todo_by_id returns None for non-existent ID."""
        result = self.store.get_todo_by_id(999)
        
        assert result is None
    
    def test_update_todo_updates_existing_item(self):
        """Test that update_todo updates an existing item."""
        original_todo = Todo(id=1, title="Original title")
        self.store.add_todo(original_todo)
        
        updated_todo = Todo(id=1, title="Updated title", status=TodoStatus.COMPLETE)
        result = self.store.update_todo(updated_todo)
        
        assert result == updated_todo
        assert self.store.get_todo_by_id(1) == updated_todo
    
    def test_update_todo_returns_none_for_nonexistent_id(self):
        """Test that update_todo returns None for non-existent ID."""
        todo = Todo(id=999, title="Non-existent todo")
        result = self.store.update_todo(todo)
        
        assert result is None
    
    def test_delete_todo_removes_item_from_store(self):
        """Test that delete_todo removes an item from the store."""
        todo = Todo(id=1, title="Test todo")
        self.store.add_todo(todo)
        
        result = self.store.delete_todo(1)
        
        assert result
        assert self.store.get_todo_by_id(1) is None
    
    def test_delete_todo_returns_false_for_nonexistent_id(self):
        """Test that delete_todo returns False for non-existent ID."""
        result = self.store.delete_todo(999)
        
        assert not result
    
    def test_get_all_todos_returns_all_items(self):
        """Test that get_all_todos returns all items in the store."""
        todo1 = Todo(id=1, title="First todo")
        todo2 = Todo(id=2, title="Second todo")
        self.store.add_todo(todo1)
        self.store.add_todo(todo2)
        
        all_todos = self.store.get_all_todos()
        
        assert len(all_todos) == 2
        assert todo1 in all_todos
        assert todo2 in all_todos
    
    def test_get_todos_by_status_filters_correctly(self):
        """Test that get_todos_by_status filters items by status."""
        pending_todo = Todo(id=1, title="Pending todo", status=TodoStatus.PENDING)
        complete_todo = Todo(id=2, title="Complete todo", status=TodoStatus.COMPLETE)
        self.store.add_todo(pending_todo)
        self.store.add_todo(complete_todo)
        
        pending_todos = self.store.get_todos_by_status(TodoStatus.PENDING)
        complete_todos = self.store.get_todos_by_status(TodoStatus.COMPLETE)
        
        assert len(pending_todos) == 1
        assert pending_todos[0] == pending_todo
        assert len(complete_todos) == 1
        assert complete_todos[0] == complete_todo
    
    def test_clear_all_removes_all_items(self):
        """Test that clear_all removes all items from the store."""
        todo1 = Todo(id=1, title="First todo")
        todo2 = Todo(id=2, title="Second todo")
        self.store.add_todo(todo1)
        self.store.add_todo(todo2)
        
        self.store.clear_all()
        
        assert len(self.store.get_all_todos()) == 0
        assert self.store.get_todo_by_id(1) is None
        assert self.store.get_todo_by_id(2) is None
    
    def test_exists_returns_true_for_existing_id(self):
        """Test that exists returns True for existing ID."""
        todo = Todo(id=1, title="Test todo")
        self.store.add_todo(todo)
        
        assert self.store.exists(1)
    
    def test_exists_returns_false_for_nonexistent_id(self):
        """Test that exists returns False for non-existent ID."""
        assert not self.store.exists(999)
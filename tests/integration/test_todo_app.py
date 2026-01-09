"""
Integration tests for the Todo Application.
"""

from src.store.todo_store import TodoStore
from src.store.id_generator import IDGenerator
from src.services.todo_service import TodoService
from src.models.todo import TodoStatus


class TestTodoAppIntegration:
    """Integration tests for the Todo Application components."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.store = TodoStore()
        self.id_generator = IDGenerator()
        self.service = TodoService(self.store, self.id_generator)
    
    def test_full_workflow_add_update_complete_delete(self):
        """Test the full workflow: add, update, complete, delete."""
        # Add a todo
        added_todo = self.service.add_todo("Buy groceries", "Milk, bread, eggs")
        assert added_todo.id == 1
        assert added_todo.title == "Buy groceries"
        assert added_todo.description == "Milk, bread, eggs"
        assert added_todo.status == TodoStatus.PENDING
        
        # Update the todo
        updated_todo = self.service.update_todo(1, title="Buy groceries and cook dinner")
        assert updated_todo is not None
        assert updated_todo.title == "Buy groceries and cook dinner"
        assert updated_todo.description == "Milk, bread, eggs"  # Description should remain unchanged
        
        # Mark as complete
        completed_todo = self.service.mark_complete(1)
        assert completed_todo is not None
        assert completed_todo.status == TodoStatus.COMPLETE
        
        # Verify it appears in complete todos
        complete_todos = self.service.get_todos_by_status(TodoStatus.COMPLETE)
        assert len(complete_todos) == 1
        assert complete_todos[0].id == 1
        
        # Delete the todo
        delete_result = self.service.delete_todo(1)
        assert delete_result
        
        # Verify it's gone
        assert self.service.get_todo_by_id(1) is None
        assert len(self.service.get_all_todos()) == 0
    
    def test_multiple_todos_with_different_statuses(self):
        """Test handling multiple todos with different statuses."""
        # Add multiple todos
        todo1 = self.service.add_todo("Task 1")
        todo2 = self.service.add_todo("Task 2")
        todo3 = self.service.add_todo("Task 3")
        
        # Mark one as complete
        self.service.mark_complete(todo2.id)
        
        # Verify counts
        all_todos = self.service.get_all_todos()
        assert len(all_todos) == 3
        
        pending_todos = self.service.get_todos_by_status(TodoStatus.PENDING)
        assert len(pending_todos) == 2
        pending_ids = [todo.id for todo in pending_todos]
        assert todo1.id in pending_ids
        assert todo3.id in pending_ids
        
        complete_todos = self.service.get_todos_by_status(TodoStatus.COMPLETE)
        assert len(complete_todos) == 1
        assert complete_todos[0].id == todo2.id
    
    def test_consecutive_id_generation(self):
        """Test that IDs are generated consecutively."""
        todo1 = self.service.add_todo("First task")
        todo2 = self.service.add_todo("Second task")
        todo3 = self.service.add_todo("Third task")
        
        assert todo1.id == 1
        assert todo2.id == 2
        assert todo3.id == 3
        
        # Delete middle item and add another
        self.service.delete_todo(2)
        todo4 = self.service.add_todo("Fourth task")
        
        assert todo4.id == 4  # Next ID should continue from sequence
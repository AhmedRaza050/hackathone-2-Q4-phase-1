import pytest
from src.services.todo_service import TodoService
from src.models.todo import Todo


class TestTodoService:
    """Test cases for the TodoService."""
    
    def test_add_todo_success(self):
        """Test adding a new todo successfully."""
        service = TodoService()
        
        result = service.add_todo("Test Todo", "Test Description")
        
        assert isinstance(result, Todo)
        assert result.id == 1
        assert result.title == "Test Todo"
        assert result.description == "Test Description"
        assert result.completed is False
        assert len(service.todos) == 1
    
    def test_add_todo_without_description(self):
        """Test adding a todo without description."""
        service = TodoService()
        
        result = service.add_todo("Test Todo")
        
        assert isinstance(result, Todo)
        assert result.id == 1
        assert result.title == "Test Todo"
        assert result.description is None
        assert result.completed is False
        assert len(service.todos) == 1
    
    def test_add_todo_empty_title_error(self):
        """Test that adding a todo with empty title raises ValueError."""
        service = TodoService()
        
        with pytest.raises(ValueError, match="Title must be provided and not empty"):
            service.add_todo("")
        
        with pytest.raises(ValueError, match="Title must be provided and not empty"):
            service.add_todo("   ")  # whitespace only
    
    def test_view_todos_empty(self):
        """Test viewing todos when the list is empty."""
        service = TodoService()
        
        result = service.view_todos()
        
        assert result == []
        assert len(result) == 0
    
    def test_view_todos_with_items(self):
        """Test viewing todos when the list has items."""
        service = TodoService()
        service.add_todo("First Todo")
        service.add_todo("Second Todo")
        
        result = service.view_todos()
        
        assert len(result) == 2
        assert result[0].title == "First Todo"
        assert result[1].title == "Second Todo"
        # Verify it's a copy by modifying result doesn't affect original
        result.clear()
        assert len(service.todos) == 2
    
    def test_update_todo_success(self):
        """Test updating an existing todo."""
        service = TodoService()
        original_todo = service.add_todo("Original Title", "Original Description")
        
        result = service.update_todo(original_todo.id, "Updated Title", "Updated Description")
        
        assert result is not None
        assert result.id == original_todo.id
        assert result.title == "Updated Title"
        assert result.description == "Updated Description"
        assert result.completed == original_todo.completed
    
    def test_update_todo_partial(self):
        """Test updating only title or description."""
        service = TodoService()
        original_todo = service.add_todo("Original Title", "Original Description")
        
        # Update only the title
        result = service.update_todo(original_todo.id, title="Updated Title")
        
        assert result is not None
        assert result.title == "Updated Title"
        assert result.description == "Original Description"  # Unchanged
        
        # Update only the description
        result = service.update_todo(original_todo.id, description="New Description")
        
        assert result is not None
        assert result.title == "Updated Title"  # Unchanged
        assert result.description == "New Description"
    
    def test_update_todo_not_found(self):
        """Test updating a todo that doesn't exist."""
        service = TodoService()
        
        result = service.update_todo(999, "New Title")
        
        assert result is None
    
    def test_delete_todo_success(self):
        """Test deleting an existing todo."""
        service = TodoService()
        todo_to_delete = service.add_todo("Todo to Delete")
        service.add_todo("Another Todo")  # Add another to verify deletion is specific
        
        result = service.delete_todo(todo_to_delete.id)
        
        assert result is True
        assert len(service.todos) == 1
        assert service.todos[0].title == "Another Todo"
    
    def test_delete_todo_not_found(self):
        """Test deleting a todo that doesn't exist."""
        service = TodoService()
        
        result = service.delete_todo(999)
        
        assert result is False
        assert len(service.todos) == 0
    
    def test_mark_complete_success(self):
        """Test marking a todo as complete."""
        service = TodoService()
        todo = service.add_todo("Test Todo")
        
        result = service.mark_complete(todo.id, True)
        
        assert result is not None
        assert result.completed is True
    
    def test_mark_incomplete(self):
        """Test marking a todo as incomplete."""
        service = TodoService()
        todo = service.add_todo("Test Todo")
        # First mark as complete
        service.mark_complete(todo.id, True)
        
        result = service.mark_complete(todo.id, False)
        
        assert result is not None
        assert result.completed is False
    
    def test_mark_complete_not_found(self):
        """Test marking a todo as complete when it doesn't exist."""
        service = TodoService()
        
        result = service.mark_complete(999, True)
        
        assert result is None
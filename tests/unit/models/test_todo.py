import pytest
from datetime import datetime
from src.models.todo import Todo


class TestTodo:
    """Test cases for the Todo model."""
    
    def test_create_todo_with_required_fields(self):
        """Test creating a todo with required fields."""
        todo = Todo(id=1, title="Test Todo")
        
        assert todo.id == 1
        assert todo.title == "Test Todo"
        assert todo.description is None
        assert todo.completed is False
        assert isinstance(todo.created_at, datetime)
    
    def test_create_todo_with_all_fields(self):
        """Test creating a todo with all fields."""
        test_time = datetime.now()
        todo = Todo(
            id=1,
            title="Test Todo",
            description="Test Description",
            completed=True,
            created_at=test_time
        )
        
        assert todo.id == 1
        assert todo.title == "Test Todo"
        assert todo.description == "Test Description"
        assert todo.completed is True
        assert todo.created_at == test_time
    
    def test_str_representation_completed(self):
        """Test string representation of a completed todo."""
        todo = Todo(id=1, title="Test Todo", completed=True)
        expected = f"[✓] 1. Test Todo - No description"
        
        assert str(todo) == expected
    
    def test_str_representation_incomplete(self):
        """Test string representation of an incomplete todo."""
        todo = Todo(id=1, title="Test Todo", description="Test Description")
        expected = f"[○] 1. Test Todo - Test Description"
        
        assert str(todo) == expected
    
    def test_to_dict(self):
        """Test converting todo to dictionary."""
        test_time = datetime(2023, 1, 1, 12, 0, 0)
        todo = Todo(
            id=1,
            title="Test Todo",
            description="Test Description",
            completed=True,
            created_at=test_time
        )
        
        result = todo.to_dict()
        
        expected = {
            "id": 1,
            "title": "Test Todo",
            "description": "Test Description",
            "completed": True,
            "created_at": "2023-01-01T12:00:00"
        }
        
        assert result == expected
    
    def test_from_dict(self):
        """Test creating todo from dictionary."""
        data = {
            "id": 1,
            "title": "Test Todo",
            "description": "Test Description",
            "completed": True,
            "created_at": "2023-01-01T12:00:00"
        }
        
        todo = Todo.from_dict(data)
        
        assert todo.id == 1
        assert todo.title == "Test Todo"
        assert todo.description == "Test Description"
        assert todo.completed is True
        assert todo.created_at == datetime(2023, 1, 1, 12, 0, 0)
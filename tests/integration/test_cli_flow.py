import pytest
from src.cli.main import TodoCLI
from src.services.todo_service import TodoService


class TestCLIIntegration:
    """Integration tests for the CLI application."""
    
    def test_full_workflow(self):
        """Test the complete workflow of adding, viewing, updating, and deleting todos."""
        # Create a CLI instance
        cli = TodoCLI()
        service = cli.service
        
        # Initially, there should be no todos
        assert len(service.view_todos()) == 0
        
        # Add a few todos
        todo1 = service.add_todo("First Todo", "Description for first todo")
        todo2 = service.add_todo("Second Todo", "Description for second todo")
        
        # Verify the todos were added
        todos = service.view_todos()
        assert len(todos) == 2
        assert todos[0].title == "First Todo"
        assert todos[1].title == "Second Todo"
        
        # Update a todo
        updated_todo = service.update_todo(todo1.id, "Updated First Todo", "Updated description")
        assert updated_todo.title == "Updated First Todo"
        assert updated_todo.description == "Updated description"
        
        # Mark a todo as complete
        completed_todo = service.mark_complete(todo2.id, True)
        assert completed_todo.completed is True
        
        # Delete a todo
        delete_result = service.delete_todo(todo1.id)
        assert delete_result is True
        
        # Verify the deleted todo is gone and the other remains
        remaining_todos = service.view_todos()
        assert len(remaining_todos) == 1
        assert remaining_todos[0].id == todo2.id
        assert remaining_todos[0].completed is True
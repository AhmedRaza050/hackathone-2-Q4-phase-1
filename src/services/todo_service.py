from typing import List, Optional
from src.models.todo import Todo
import itertools


class TodoService:
    """
    Service class that handles all business logic for todo operations.
    Uses in-memory storage for todos during runtime.
    """
    
    def __init__(self):
        """Initialize the service with an empty list of todos and an ID counter."""
        self.todos: List[Todo] = []
        self._id_counter = itertools.count(1)
        
    def add_todo(self, title: str, description: Optional[str] = None) -> Todo:
        """
        Add a new todo to the list.
        
        Args:
            title: The title of the todo
            description: Optional description of the todo
            
        Returns:
            The created Todo object
        """
        if not title or len(title.strip()) == 0:
            raise ValueError("Title must be provided and not empty")
            
        todo_id = next(self._id_counter)
        new_todo = Todo(id=todo_id, title=title, description=description)
        self.todos.append(new_todo)
        return new_todo
    
    def view_todos(self) -> List[Todo]:
        """
        Get all todos in the list.
        
        Returns:
            List of all Todo objects
        """
        return self.todos.copy()
    
    def update_todo(self, todo_id: int, title: Optional[str] = None, description: Optional[str] = None) -> Optional[Todo]:
        """
        Update an existing todo's title or description.
        
        Args:
            todo_id: The ID of the todo to update
            title: New title (optional)
            description: New description (optional)
            
        Returns:
            The updated Todo object, or None if not found
        """
        for todo in self.todos:
            if todo.id == todo_id:
                if title is not None:
                    todo.title = title
                if description is not None:
                    todo.description = description
                return todo
        return None
    
    def delete_todo(self, todo_id: int) -> bool:
        """
        Delete a todo by its ID.
        
        Args:
            todo_id: The ID of the todo to delete
            
        Returns:
            True if the todo was deleted, False if not found
        """
        for i, todo in enumerate(self.todos):
            if todo.id == todo_id:
                del self.todos[i]
                return True
        return False
    
    def mark_complete(self, todo_id: int, completed: bool = True) -> Optional[Todo]:
        """
        Mark a todo as complete or incomplete.
        
        Args:
            todo_id: The ID of the todo to update
            completed: Whether the todo is completed (default True)
            
        Returns:
            The updated Todo object, or None if not found
        """
        for todo in self.todos:
            if todo.id == todo_id:
                todo.completed = completed
                return todo
        return None
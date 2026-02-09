from src.services.todo_service import TodoService
from src.models.todo import Todo
from typing import Optional
import sys


class TodoCLI:
    """
    Command-line interface for the Todo application.
    Provides a menu-driven interface for interacting with todos.
    """
    
    def __init__(self):
        """Initialize the CLI with a TodoService instance."""
        self.service = TodoService()
        
    def display_menu(self):
        """Display the main menu options."""
        print("\n======= TODO APPLICATION =======")
        print("1. Add a new todo")
        print("2. View all todos")
        print("3. Update a todo")
        print("4. Delete a todo")
        print("5. Mark todo as complete/incomplete")
        print("6. Exit")
        print("===============================")
        
    def get_user_choice(self) -> int:
        """Get and validate the user's menu choice."""
        while True:
            try:
                choice = int(input("Enter your choice (1-6): "))
                if 1 <= choice <= 6:
                    return choice
                else:
                    print("Invalid choice. Please enter a number between 1 and 6.")
            except ValueError:
                print("Invalid input. Please enter a number between 1 and 6.")
                
    def add_todo(self):
        """Handle adding a new todo."""
        print("\n--- Add New Todo ---")
        title = input("Enter the title: ").strip()
        
        if not title:
            print("Title cannot be empty!")
            return
        
        description = input("Enter the description (optional, press Enter to skip): ").strip()
        description = description if description else None
        
        try:
            new_todo = self.service.add_todo(title, description)
            print(f"Todo added successfully! ID: {new_todo.id}")
        except ValueError as e:
            print(f"Error: {e}")
        
    def view_todos(self):
        """Handle viewing all todos."""
        print("\n--- All Todos ---")
        todos = self.service.view_todos()
        
        if not todos:
            print("No todos found.")
        else:
            for todo in todos:
                print(todo)
                
    def update_todo(self):
        """Handle updating an existing todo."""
        print("\n--- Update Todo ---")
        todos = self.service.view_todos()
        
        if not todos:
            print("No todos found to update.")
            return
            
        self.display_todos_list(todos)
        
        try:
            todo_id = int(input("Enter the ID of the todo to update: "))
        except ValueError:
            print("Invalid ID. Please enter a number.")
            return
            
        # Find the todo to update
        todo_to_update = None
        for todo in todos:
            if todo.id == todo_id:
                todo_to_update = todo
                break
                
        if not todo_to_update:
            print(f"No todo found with ID {todo_id}.")
            return
            
        print(f"Current title: {todo_to_update.title}")
        new_title = input("Enter new title (press Enter to keep current): ").strip()
        new_title = new_title if new_title else None
        
        print(f"Current description: {todo_to_update.description or 'None'}")
        new_description = input("Enter new description (press Enter to keep current): ").strip()
        new_description = new_description if new_description else None
        
        # Update the todo
        updated_todo = self.service.update_todo(todo_id, new_title, new_description)
        if updated_todo:
            print(f"Todo with ID {todo_id} updated successfully!")
        else:
            print(f"Failed to update todo with ID {todo_id}.")
        
    def delete_todo(self):
        """Handle deleting a todo."""
        print("\n--- Delete Todo ---")
        todos = self.service.view_todos()
        
        if not todos:
            print("No todos found to delete.")
            return
            
        self.display_todos_list(todos)
        
        try:
            todo_id = int(input("Enter the ID of the todo to delete: "))
        except ValueError:
            print("Invalid ID. Please enter a number.")
            return
            
        # Ask for confirmation
        confirm = input(f"Are you sure you want to delete todo with ID {todo_id}? (y/N): ").lower()
        if confirm != 'y':
            print("Deletion cancelled.")
            return
            
        if self.service.delete_todo(todo_id):
            print(f"Todo with ID {todo_id} deleted successfully!")
        else:
            print(f"No todo found with ID {todo_id}.")
        
    def mark_complete(self):
        """Handle marking a todo as complete/incomplete."""
        print("\n--- Mark Todo Complete/Incomplete ---")
        todos = self.service.view_todos()
        
        if not todos:
            print("No todos found.")
            return
            
        self.display_todos_list(todos)
        
        try:
            todo_id = int(input("Enter the ID of the todo to mark: "))
        except ValueError:
            print("Invalid ID. Please enter a number.")
            return
            
        # Find the todo
        todo_to_mark = None
        for todo in todos:
            if todo.id == todo_id:
                todo_to_mark = todo
                break
                
        if not todo_to_mark:
            print(f"No todo found with ID {todo_id}.")
            return
            
        # Toggle completion status
        new_status = not todo_to_mark.completed
        updated_todo = self.service.mark_complete(todo_id, new_status)
        
        if updated_todo:
            status_text = "completed" if new_status else "incomplete"
            print(f"Todo with ID {todo_id} marked as {status_text}!")
        else:
            print(f"Failed to update todo with ID {todo_id}.")
        
    def display_todos_list(self, todos: list):
        """Helper method to display a list of todos."""
        print("Current todos:")
        for todo in todos:
            print(f"  {todo}")
        
    def run(self):
        """Main application loop."""
        print("Welcome to the Todo Application!")
        
        while True:
            self.display_menu()
            choice = self.get_user_choice()
            
            if choice == 1:
                self.add_todo()
            elif choice == 2:
                self.view_todos()
            elif choice == 3:
                self.update_todo()
            elif choice == 4:
                self.delete_todo()
            elif choice == 5:
                self.mark_complete()
            elif choice == 6:
                print("Thank you for using the Todo Application. Goodbye!")
                sys.exit(0)


def main():
    """Entry point for the application."""
    cli = TodoCLI()
    cli.run()


if __name__ == "__main__":
    main()
"""
CLI interface for the todo application.
"""

import sys
from typing import List, Optional
from src.services.todo_service import TodoService
from src.models.todo import TodoStatus


class TodoCLI:
    """
    Command-line interface for the todo application.
    """
    
    def __init__(self, service: TodoService):
        """
        Initialize the CLI interface.
        
        Args:
            service (TodoService): The todo service to interact with
        """
        self.service = service
        self.running = True
    
    def run(self) -> None:
        """
        Start the command loop for the CLI application.
        """
        print("✨ Welcome to your graceful Todo Workspace! Let's get things done today. ✨")
        print("\nAvailable commands:")
        print("1. Add task")
        print("2. Update task")
        print("3. Delete task")
        print("4. View tasks")
        print("5. Complete task")
        print("6. Exit")
        print("7. Help")
        
        while self.running:
            try:
                command_input = input("\n> ").strip()
                if not command_input:
                    continue
                
                self.process_command(command_input)
            except KeyboardInterrupt:
                print("\nGoodbye!")
                break
            except EOFError:
                print("\nGoodbye!")
                break
    
    def process_command(self, command_input: str) -> None:
        """
        Process a command input from the user.
        
        Args:
            command_input (str): The command input from the user
        """
        parts = command_input.split(maxsplit=2)
        command = parts[0].lower()
        
        if command == "exit":
            self.handle_exit()
        elif command == "help":
            self.handle_help()
        elif command == "add":
            self.handle_add(parts)
        elif command == "update":
            self.handle_update(parts)
        elif command == "delete":
            self.handle_delete(parts)
        elif command == "view":
            self.handle_view(parts)
        elif command == "complete":
            self.handle_complete(parts)
        else:
            print(f"Error: Unknown command '{command}'. Use 'help' to see available commands.")
    
    def handle_add(self, parts: List[str]) -> None:
        """
        Handle the 'add' command.
        
        Args:
            parts (List[str]): The command parts split by spaces
        """
        if len(parts) < 2:
            print("Error: Invalid arguments for 'add'. Usage: add <title>")
            return
        
        title = parts[1]
        if len(parts) > 2:
            title = parts[1] + " " + parts[2]  # Handle titles with spaces
        
        try:
            todo = self.service.add_todo(title)
            print(f"Todo added with ID: {todo.id}")
        except ValueError as e:
            print(f"Error: {e}")
    
    def handle_update(self, parts: List[str]) -> None:
        """
        Handle the 'update' command.
        
        Args:
            parts (List[str]): The command parts split by spaces
        """
        if len(parts) < 3:
            print("Error: Invalid arguments for 'update'. Usage: update <id> <new_title>")
            return
        
        try:
            todo_id = int(parts[1])
        except ValueError:
            print("Error: ID must be a number")
            return
        
        new_title = parts[2]
        
        try:
            result = self.service.update_todo(todo_id, title=new_title)
            if result:
                print(f"Todo {todo_id} updated")
            else:
                print(f"Error: Todo with ID {todo_id} does not exist")
        except ValueError as e:
            print(f"Error: {e}")
    
    def handle_delete(self, parts: List[str]) -> None:
        """
        Handle the 'delete' command.
        
        Args:
            parts (List[str]): The command parts split by spaces
        """
        if len(parts) < 2:
            print("Error: Invalid arguments for 'delete'. Usage: delete <id>")
            return
        
        try:
            todo_id = int(parts[1])
        except ValueError:
            print("Error: ID must be a number")
            return
        
        confirm = input(f"Are you sure you want to delete todo {todo_id}? (yes/no): ").strip().lower()
        if confirm not in ["yes", "y"]:
            print("Deletion cancelled.")
            return

        if self.service.delete_todo(todo_id):
            print(f"Todo {todo_id} deleted")
        else:
            print(f"Error: Todo with ID {todo_id} does not exist")
    
    def handle_view(self, parts: List[str]) -> None:
        """
        Handle the 'view' command.
        
        Args:
            parts (List[str]): The command parts split by spaces
        """
        if len(parts) > 1:
            status_str = parts[1].lower()
            if status_str == "pending":
                todos = self.service.get_todos_by_status(TodoStatus.PENDING)
            elif status_str == "complete":
                todos = self.service.get_todos_by_status(TodoStatus.COMPLETE)
            else:
                print(f"Error: Invalid status '{status_str}'. Use 'pending' or 'complete'")
                return
        else:
            todos = self.service.get_all_todos()
        
        if not todos:
            if len(parts) > 1:
                print(f"No {parts[1]} todos found")
            else:
                print("No todos found")
        else:
            for todo in todos:
                status_display = "complete" if todo.is_complete else "pending"
                desc_part = f", Description: {todo.description}" if todo.description else ""
                print(f"ID: {todo.id}, Title: {todo.title}, Status: {status_display}{desc_part}")
    
    def handle_complete(self, parts: List[str]) -> None:
        """
        Handle the 'complete' command.
        
        Args:
            parts (List[str]): The command parts split by spaces
        """
        if len(parts) < 2:
            print("Error: Invalid arguments for 'complete'. Usage: complete <id>")
            return
        
        try:
            todo_id = int(parts[1])
        except ValueError:
            print("Error: ID must be a number")
            return
        
        result = self.service.mark_complete(todo_id)
        if result:
            print(f"Todo {todo_id} marked as complete")
        else:
            print(f"Error: Todo with ID {todo_id} does not exist")
    
    def handle_exit(self) -> None:
        """
        Handle the 'exit' command.
        """
        self.running = False
        print("Goodbye!")
    
    def handle_help(self) -> None:
        """
        Handle the 'help' command.
        """
        help_text = """
Available commands:
  add <title>           - Add a new todo item
  update <id> <title>   - Update the title of an existing todo item
  delete <id>           - Delete a todo item
  view                  - View all todo items
  view pending          - View only pending todo items
  view complete         - View only complete todo items
  complete <id>         - Mark a todo item as complete
  exit                  - Exit the application
  help                  - Show this help message
        """
        print(help_text.strip())
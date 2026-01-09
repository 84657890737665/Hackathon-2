"""
Main entry point for the Todo Application.
"""

from src.store.todo_store import TodoStore
from src.store.id_generator import IDGenerator
from src.services.todo_service import TodoService
from src.cli.todo_cli import TodoCLI


def main():
    """
    Main function to run the Todo Application.
    """
    # Initialize the components
    store = TodoStore()
    id_generator = IDGenerator()
    service = TodoService(store, id_generator)
    cli = TodoCLI(service)

    # Run the application
    cli.run()


if __name__ == "__main__":
    main()
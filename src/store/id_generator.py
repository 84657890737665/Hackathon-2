"""
ID generation mechanism for creating unique identifiers for todo items.
"""


class IDGenerator:
    """
    Generates unique sequential IDs for todo items.
    """
    
    def __init__(self, start_id: int = 1):
        """
        Initialize the ID generator.
        
        Args:
            start_id (int): The starting ID value (default: 1)
        """
        self._current_id = start_id - 1  # Will increment to start_id on first call
    
    def generate_next_id(self) -> int:
        """
        Generate and return the next unique ID.
        
        Returns:
            int: The next unique ID
        """
        self._current_id += 1
        return self._current_id
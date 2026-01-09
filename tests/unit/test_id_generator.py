"""
Unit tests for the IDGenerator class.
"""

from src.store.id_generator import IDGenerator


class TestIDGenerator:
    """Test cases for the IDGenerator class."""
    
    def test_default_start_id_generates_sequential_ids(self):
        """Test that default start ID generates sequential IDs starting from 1."""
        generator = IDGenerator()
        
        assert generator.generate_next_id() == 1
        assert generator.generate_next_id() == 2
        assert generator.generate_next_id() == 3
    
    def test_custom_start_id_generates_sequential_ids(self):
        """Test that custom start ID generates sequential IDs from the specified value."""
        generator = IDGenerator(start_id=5)
        
        assert generator.generate_next_id() == 5
        assert generator.generate_next_id() == 6
        assert generator.generate_next_id() == 7
    
    def test_multiple_instances_have_independent_sequences(self):
        """Test that multiple IDGenerator instances have independent sequences."""
        generator1 = IDGenerator()
        generator2 = IDGenerator()
        
        assert generator1.generate_next_id() == 1
        assert generator2.generate_next_id() == 1
        assert generator1.generate_next_id() == 2
        assert generator2.generate_next_id() == 2
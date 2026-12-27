# test_hashzonechain.py
"""
Tests for HashZoneChain module.
"""

import unittest
from hashzonechain import HashZoneChain

class TestHashZoneChain(unittest.TestCase):
    """Test cases for HashZoneChain class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = HashZoneChain()
        self.assertIsInstance(instance, HashZoneChain)
        
    def test_run_method(self):
        """Test the run method."""
        instance = HashZoneChain()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()

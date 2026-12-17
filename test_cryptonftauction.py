# test_cryptonftauction.py
"""
Tests for CryptoNFTAuction module.
"""

import unittest
from cryptonftauction import CryptoNFTAuction

class TestCryptoNFTAuction(unittest.TestCase):
    """Test cases for CryptoNFTAuction class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = CryptoNFTAuction()
        self.assertIsInstance(instance, CryptoNFTAuction)
        
    def test_run_method(self):
        """Test the run method."""
        instance = CryptoNFTAuction()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()

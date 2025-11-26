import unittest
import hashlib
from unittest.mock import patch, mock_open
from main import get_greeting, hash_string, greet_users


class TestMain(unittest.TestCase):
    def test_get_greeting(self):
        self.assertEqual(get_greeting(), "Hello, World!")

    def test_hash_string(self):
        expected_hash = hashlib.sha256("Hello, World!".encode()).hexdigest()
        self.assertEqual(hash_string("Hello, World!"), expected_hash)

    @patch("builtins.open", new_callable=mock_open, read_data="ID,Name,Email,Age,City\n1,Test User,test@example.com,30,Test City")
    @patch("builtins.print")
    def test_greet_users(self, mock_print, mock_file):
        greet_users("dummy.csv")
        mock_print.assert_called_with("Hello, World! Test User")


if __name__ == '__main__':
    unittest.main()

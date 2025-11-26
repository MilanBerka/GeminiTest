import unittest
import hashlib
from main import get_greeting, hash_string


class TestMain(unittest.TestCase):
    def test_get_greeting(self):
        self.assertEqual(get_greeting(), "Hello, World!")

    def test_hash_string(self):
        expected_hash = hashlib.sha256("Hello, World!".encode()).hexdigest()
        self.assertEqual(hash_string("Hello, World!"), expected_hash)


if __name__ == '__main__':
    unittest.main()

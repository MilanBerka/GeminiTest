import unittest
from main import get_greeting


class TestMain(unittest.TestCase):
    def test_get_greeting(self):
        self.assertEqual(get_greeting(), "Hello, World!")


if __name__ == '__main__':
    unittest.main()

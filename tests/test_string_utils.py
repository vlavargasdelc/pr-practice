import unittest
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from string_utils import reverse_string, count_vowels, is_palindrome


class TestStringUtils(unittest.TestCase):
    def test_reverse_string(self):
        self.assertEqual(reverse_string("hello"), "olleh")

    def test_count_vowels(self):
        self.assertEqual(count_vowels("Hello World"), 3)

    def test_is_palindrome(self):
        self.assertTrue(is_palindrome("Anita lava la tina"))
        self.assertFalse(is_palindrome("Hello World"))


if __name__ == "__main__":
    unittest.main()

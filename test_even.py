import unittest
from even import is_even


class TestIsEven(unittest.TestCase):
    def test_is_even(self):
        test_cases = [
            (10, True),
            (7, False),
            (-4, True),
            (-3, False),
            (0, True)
        ]
        for num, expected in test_cases:
            with self.subTest(num=num):
                self.assertEqual(is_even(num), expected)
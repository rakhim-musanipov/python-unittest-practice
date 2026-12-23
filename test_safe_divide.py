import unittest
from safe_divide import safe_divide


class TestSafeDivide(unittest.TestCase):

    def test_division(self):
        self.assertEqual(safe_divide(10, 2), 5.0)

    def test_division_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            safe_divide(10, 0)
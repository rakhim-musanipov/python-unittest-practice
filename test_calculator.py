import unittest
from calculator import calculator


class TestCalculator(unittest.TestCase):

    def test_add(self):
        self.assertEqual(calculator(10, 5, 'add'), 15)

    def test_subtract(self):
        self.assertEqual(calculator(10, 5, 'subtract'), 5)

    def test_multiply(self):
        self.assertEqual(calculator(10, 5, 'multiply'), 50)

    def test_divide(self):
        self.assertEqual(calculator(10, 5, 'divide'), 2.0)

    def test_divide_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            calculator(10, 0, 'divide')

    def test_invalid_operation(self):
        with self.assertRaises(ValueError):
            calculator(10, 5, 'unknown')

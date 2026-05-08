import os
import sys
import unittest

sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from calculator import calculate


class TestCalculator(unittest.TestCase):
    def test_addition(self):
        self.assertEqual(calculate(2, 3, "+"), 5)
        self.assertEqual(calculate(-1, 5, "+"), 4)

    def test_subtraction(self):
        self.assertEqual(calculate(10, 4, "-"), 6)
        self.assertEqual(calculate(0, 7, "-"), -7)

    def test_multiplication(self):
        self.assertEqual(calculate(6, 7, "*"), 42)
        self.assertEqual(calculate(-3, 5, "*"), -15)

    def test_division(self):
        self.assertEqual(calculate(8, 2, "/"), 4)
        self.assertAlmostEqual(calculate(7, 2, "/"), 3.5)

    def test_division_by_zero(self):
        with self.assertRaisesRegex(ValueError, "division by zero is not allowed"):
            calculate(5, 0, "/")

    def test_unsupported_operator(self):
        with self.assertRaisesRegex(ValueError, "unsupported operator"):
            calculate(1, 2, "%")


if __name__ == "__main__":
    unittest.main()

import unittest

from calculator import add, calculate, divide, multiply, subtract


class CalculatorTestCase(unittest.TestCase):
    def test_adds_two_numbers(self):
        self.assertEqual(add(2, 3), 5)
        self.assertEqual(add(-2, 3), 1)

    def test_subtracts_two_numbers(self):
        self.assertEqual(subtract(10, 4), 6)
        self.assertEqual(subtract(4, 10), -6)

    def test_multiplies_two_numbers(self):
        self.assertEqual(multiply(6, 7), 42)
        self.assertEqual(multiply(-3, 5), -15)

    def test_divides_two_numbers(self):
        self.assertEqual(divide(10, 2), 5)
        self.assertEqual(divide(7, 2), 3.5)

    def test_division_by_zero_raises_error(self):
        with self.assertRaises(ValueError):
            divide(10, 0)

    def test_calculate_uses_operator(self):
        self.assertEqual(calculate(8, "+", 2), 10)
        self.assertEqual(calculate(8, "-", 2), 6)
        self.assertEqual(calculate(8, "*", 2), 16)
        self.assertEqual(calculate(8, "/", 2), 4)

    def test_calculate_rejects_unsupported_operator(self):
        with self.assertRaises(ValueError):
            calculate(8, "%", 2)


if __name__ == "__main__":
    unittest.main()

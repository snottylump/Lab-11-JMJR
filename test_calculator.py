# https://github.com/snottylump/Lab-11-JMJR#
# Partner 1: Joel Melendez
# Partner 2: Jordan Robinson

import unittest
import calculator


class TestCalculator(unittest.TestCase):
    ######### Partner 2
    def test_add(self):  # 3 assertions
        self.assertEqual(calculator.add(1, 2), 3)
        self.assertEqual(calculator.add(2, 3), 5)
        self.assertEqual(calculator.add(3, 4), 7)

    def test_subtract(self):  # 3 assertions
        self.assertEqual(calculator.subtract(4, 2), 2)
        self.assertEqual(calculator.subtract(6, 3), 3)
        self.assertEqual(calculator.subtract(10, 1), 9)

    ######## Partner 1
    def test_multiply(self):  # 3 assertions
        self.assertEqual(calculator.mul(1, 2), 2)
        self.assertEqual(calculator.mul(1, -2), -2)
        self.assertEqual(calculator.mul(1, 0), 0)
        self.assertAlmostEqual(calculator.mul(1.1, 2.2), 2.42, msg="Should be close to 2.42")

    def test_divide(self):  # 3 assertions
        self.assertEqual(calculator.div(2, 4), 2)
        self.assertRaises(ZeroDivisionError, calculator.div, 0, 5)

    ######## Partner 2

    def test_divide_by_zero(self):  # 1 assertion
        with self.assertRaises(ZeroDivisionError):
            calculator.div(0, 5)

    def test_logarithm(self):  # 3 assertions
        self.assertEqual(calculator.logarithm(4, 2), 2.0)
        self.assertEqual(calculator.logarithm(9, 3), 2.0)
        self.assertEqual(calculator.logarithm(8, 2), 3.0)

    def test_log_invalid_base(self):  # 1 assertion
        with self.assertRaises(ZeroDivisionError):
            calculator.logarithm(3, 1)

    ######## Partner 1
    def test_log_invalid_argument(self):  # 1 assertion
        # with self.assertRaises(ValueError):
        #     calculator.logarithm(1, 10)
        # with self.assertRaises(ValueError):
        #     calculator.logarithm(-2, 10)
        with self.assertRaises(ValueError):
            calculator.logarithm(10, -5)

    def test_hypotenuse(self):  # 3 assertions
        self.assertEqual(calculator.hypotenuse(3, 4), 5)
        self.assertEqual(calculator.hypotenuse(-3, 4), 5)
        with self.assertRaises(TypeError):
            calculator.hypotenuse("bad", 2)

    def test_sqrt(self):  # 3 assertions
        self.assertEqual(calculator.square_root(4), 2)
        self.assertEqual(calculator.square_root(0), 0)
        with self.assertRaises(ValueError):
            calculator.square_root(-4)
        with self.assertRaises(TypeError):
            calculator.square_root("bad")


# Do not touch this
if __name__ == "__main__":
    unittest.main()
    
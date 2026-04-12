import unittest
import calculator

class TestCalculator(unittest.TestCase):
    ######### Partner 2
    # def test_add(self): # 3 assertions
    #     fill in code

    # def test_subtract(self): # 3 assertions
    #     fill in code
    # ##########################

    ######## Partner 1
    def test_multiply(self): # 3 assertions
        self.assertEqual(calculator.multiply(1,2),2)
        self.assertEqual(calculator.multiply(1, -2), -2, )
        self.assertEqual(calculator.multiply(1, 0), 0)
        self.assertAlmostEqual(calculator.multiply(1.1,2.2),2.42, msg="Should be close to 2.42")
    def test_divide(self): # 3 assertions
        self.assertEqual(calculator.divide(2,4),2)
        self.assertRaises(ZeroDivisionError,calculator.divide,0,5)
    ######## Partner 2
    # def test_divide_by_zero(self): # 1 assertion
    #     # call division function inside, example:
    #     # with self.assertRaises(<INSERT_ERROR_TYPE>):
    #     #     div(0, 5)
    #     fill in code

    # def test_logarithm(self): # 3 assertions
    #     fill in code

    # def test_log_invalid_base(self): # 1 assertion
    #     # use same technique from test_divide_by_zero
    #     fill in code
    # ##########################
    
    ######## Partner 1
    def test_log_invalid_argument(self): # 1 assertion
        with self.assertRaises(ValueError):
            calculator.logarithm(1,10)
        with self.assertRaises(ValueError):
            calculator.logarithm(-2,10)
        with self.assertRaises(ValueError):
            calculator.logarithm(10,-5)

    def test_hypotenuse(self): # 3 assertions
        self.assertEqual(calculator.hypotenuse(3,4),5)
        self.assertEqual(calculator.hypotenuse(-3,4),5)
        with self.assertRaises(TypeError):
            calculator.hypotenuse("bad",2)
    def test_sqrt(self): # 3 assertions
        self.assertEqual(calculator.square_root(4),2)
        self.assertEqual(calculator.square_root(0),0)
        with self.assertRaises(ValueError):
            calculator.square_root(-4)
        with self.assertRaises(TypeError):
            calculator.square_root("bad")

# Do not touch this
if __name__ == "__main__":
    unittest.main()
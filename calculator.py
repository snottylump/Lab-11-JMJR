# https://github.com/snottylump/Lab-11-JMJR#
# Partner 1: Joel Melendez
# Partner 2: Jordan Robinson

"""
calculator.py
- Defines functions used to create a simple calculator

One function per operation, in order.
"""
import math


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def mul(a, b):
    return a * b


def div(a, b):
    if a == 0:
        raise ZeroDivisionError("Error: Division by Zero")
    return b/a


def logarithm(a, b):
    if b == 1:
        raise ZeroDivisionError("Error: Zero Division Error")

    elif (b < 1) or (a < 1):
        raise ValueError("Error: Math Domain Error")

    # else:
    return math.log(a, b)


def exp(a, b):
    return a**b


def hypotenuse(a, b):
    if not (str(a).isdigit() or str(b).isdigit()):
        raise TypeError("Error: Undefined Output")
    return square_root(exp(a, 2) + exp(b, 2))


def square_root(number):

    if (not isinstance(number, int)) and (not isinstance(number, float)):
        raise TypeError("Error: Type Error")

    elif number < 0:
        raise ValueError("Error: Math Domain Error")

    return math.sqrt(number)

"""Complete this function for the SCCM4910 coursework.

Place this file beside your existing lab calculator.py. The runner and
file handling are supplied; write your own processing logic and tests.
"""

from calculator import add, subtract, multiply, divide


def process_calculation(operation, a_text, b_text):
    if operation == "divide" and b == 0:
        return ("ERROR", "", "DIVISION_BY_ZERO")
    
    if operation == "add":
        result = add(a_text, b_text)
    elif operation == "subtract":
        result = subtract(a_text, b_text)
    elif operation == "multiply":
        result = multiply(a_text, b_text)
    elif operation == "divide":
        result = divide(a_text, b_text)

    

    return ("OK", result, "")

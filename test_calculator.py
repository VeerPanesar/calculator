from calculator import add, subtract, multiply, divide, CircleArea

def test_add():
    assert add(2, 3) == 5

def test_subtract():
    assert subtract(5, 3) == 2

def test_multiply():
    assert multiply(2, 3) == 6

def test_divide():
    assert divide(6, 3) == 2

def test_divide_uneve():
    assert divide(5, 2) == 2.5

def test_circleArea():
    assert CircleArea(-4) == "Error"

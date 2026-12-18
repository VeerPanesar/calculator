from batch_calculator import process_calculation

def test_process_add():
    assert process_calculation("add", "7", "8") == ("OK", 15, "")

def test_process_subtract():
    assert process_calculation("subtract", "10", "4") == ("OK", 6, "")


def test_process_multiply():
    assert process_calculation("multiply", "3", "5") == ("OK", 15, "")


def test_process_divide():
    assert process_calculation("divide", "10", "2") == ("OK", 5, "")

def test_process_division_by_zero():
    assert process_calculation("divide", "5", "0") == ("ERROR", "", "DIVISION_BY_ZERO")
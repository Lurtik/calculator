from batch_calculator import process_calculation


def test_add_returns_ok_and_sum():
    status, result, error_code = process_calculation("add", "10", "3")
    assert status == "OK"
    assert result == 13
    assert error_code == ""

def test_unknown_operation():
    status, result, error_code = process_calculation("car", "10", "3")

    assert status == "ERROR"
    assert result == ""
    assert error_code == "UNKNOWN_OPERATION"

def test_invalid_number():
    status, result, error_code = process_calculation("add", "zero", "3")

    assert status == "ERROR"
    assert result == ""
    assert error_code == "INVALID_NUMBER"

def test_division_by_zero():
    status, result, error_code = process_calculation("divide", "5", "0")

    assert status == "ERROR"
    assert result == ""
    assert error_code == "DIVISION_BY_ZERO"
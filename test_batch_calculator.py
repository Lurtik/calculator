from batch_calculator import process_calculation
import pytest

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

def test_subtract_returns_ok_and_result():
    status, result, error_code = process_calculation("subtract", "10", "3")

    assert status == "OK"
    assert result == 7
    assert error_code == ""

def test_multiply_returns_ok_and_result():
    status, result, error_code = process_calculation("multiply", "10", "3")

    assert status == "OK"
    assert result == 30
    assert error_code == ""

def test_divide_returns_ok_and_result():
    status, result, error_code = process_calculation("divide", "7", "2")

    assert status == "OK"
    assert result == 3.5
    assert error_code == ""

def test_add_negative_num_returns_ok_and_sum():
    status, result, error_code = process_calculation("add", "-10", "-3")
    assert status == "OK"
    assert result == -13
    assert error_code == ""

def test_add_whitespaces_returns_ok_and_sum():
    status, result, error_code = process_calculation(" add ", "    10 ", "3   ")
    assert status == "OK"
    assert result == 13
    assert error_code == ""

def test_add_decimals_returns_ok_and_sum():
    status, result, error_code = process_calculation("add", "0.1", "0.2")
    assert status == "OK"
    assert result == pytest.approx(0.3)
    assert error_code == ""


def test_unknown_operation_and_invalid_number(): #returns UNKNOWN_OPERATION FIRST
    status, result, error_code = process_calculation("%", "10", "three")
    assert status == "ERROR"
    assert result == ""
    assert error_code == "UNKNOWN_OPERATION"
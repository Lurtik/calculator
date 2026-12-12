from batch_calculator import process_calculation


def test_add_returns_ok_and_sum():
    status, result, error_code = process_calculation("add", "10", "3")
    assert status == "OK"
    assert result == 13
    assert error_code == ""

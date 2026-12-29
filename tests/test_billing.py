import pytest
from utils.billing import calculate_units, calculate_bill

def test_units():
    assert calculate_units(100, 150, 1) == 50

def test_multiplier():
    assert calculate_units(100, 150, 2) == 100

def test_invalid_reading():
    with pytest.raises(ValueError):
        calculate_units(200, 100, 1)

def test_bill():
    result = calculate_bill(100, 10, 50, 0, 10)
    assert result["total"] == 1155

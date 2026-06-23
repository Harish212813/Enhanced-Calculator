# tests/test_calculations.py

import pytest
from app.calculation import Calculation


@pytest.mark.parametrize(
    "operation,a,b,expected",
    [
        ("add", 2, 3, 5),
        ("subtract", 10, 4, 6),
        ("multiply", 5, 6, 30),
        ("divide", 20, 4, 5),
        ("power", 2, 3, 8),
        ("root", 27, 3, 3),
    ]
)
def test_calculation_perform(operation, a, b, expected):
    calculation = Calculation(operation, a, b)

    result = calculation.perform()

    assert result == expected


def test_calculation_invalid_operation():
    calculation = Calculation("invalid", 2, 3)

    with pytest.raises(ValueError):
        calculation.perform()


def test_calculation_divide_by_zero():
    calculation = Calculation("divide", 10, 0)

    with pytest.raises(ValueError):
        calculation.perform()
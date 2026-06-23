# tests/test_input_validators.py

import pytest
from app.input_validators import validate_number


@pytest.mark.parametrize(
    "value,expected",
    [
        ("5", 5.0),
        ("10.5", 10.5),
        ("-3", -3.0),
        ("0", 0.0),
    ]
)
def test_validate_number_valid(value, expected):
    assert validate_number(value) == expected


@pytest.mark.parametrize(
    "value",
    [
        "abc",
        "hello",
        "",
        "five",
    ]
)
def test_validate_number_invalid(value):
    with pytest.raises(ValueError):
        validate_number(value)
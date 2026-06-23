# tests/test_operations.py

import pytest
from app.operations import (
    AddStrategy,
    SubtractStrategy,
    MultiplyStrategy,
    DivideStrategy,
    PowerStrategy,
    RootStrategy,
    OperationFactory,
)


def test_add():
    assert AddStrategy().execute(2, 3) == 5


def test_subtract():
    assert SubtractStrategy().execute(5, 2) == 3


def test_multiply():
    assert MultiplyStrategy().execute(4, 3) == 12


def test_divide():
    assert DivideStrategy().execute(10, 2) == 5


def test_divide_by_zero():
    with pytest.raises(ValueError):
        DivideStrategy().execute(10, 0)


def test_power():
    assert PowerStrategy().execute(2, 3) == 8


def test_root():
    assert RootStrategy().execute(27, 3) == 3


def test_root_degree_zero():
    with pytest.raises(ValueError):
        RootStrategy().execute(16, 0)


@pytest.mark.parametrize(
    "operation,expected",
    [
        ("add", AddStrategy),
        ("subtract", SubtractStrategy),
        ("multiply", MultiplyStrategy),
        ("divide", DivideStrategy),
        ("power", PowerStrategy),
        ("root", RootStrategy),
    ]
)
def test_factory(operation, expected):
    result = OperationFactory.create_operation(operation)
    assert isinstance(result, expected)


def test_factory_invalid_operation():
    with pytest.raises(ValueError):
        OperationFactory.create_operation("invalid")
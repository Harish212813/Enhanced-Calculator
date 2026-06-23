# tests/test_exceptions.py

from app.exceptions import (
    CalculatorError,
    InvalidOperationError,
    InvalidInputError,
    HistoryError,
)


def test_calculator_error():
    error = CalculatorError("Calculator error")
    assert str(error) == "Calculator error"


def test_invalid_operation_error():
    error = InvalidOperationError("Invalid operation")
    assert str(error) == "Invalid operation"


def test_invalid_input_error():
    error = InvalidInputError("Invalid input")
    assert str(error) == "Invalid input"


def test_history_error():
    error = HistoryError("History error")
    assert str(error) == "History error"


def test_invalid_operation_is_calculator_error():
    assert issubclass(InvalidOperationError, CalculatorError)


def test_invalid_input_is_calculator_error():
    assert issubclass(InvalidInputError, CalculatorError)


def test_history_error_is_calculator_error():
    assert issubclass(HistoryError, CalculatorError)
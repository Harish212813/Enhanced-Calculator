# app/exceptions.py


class CalculatorError(Exception):
    pass


class InvalidOperationError(CalculatorError):
    pass


class InvalidInputError(CalculatorError):
    pass


class HistoryError(CalculatorError):
    pass
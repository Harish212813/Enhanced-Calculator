# app/operations.py


class AddStrategy:
    def execute(self, a, b):
        return a + b


class SubtractStrategy:
    def execute(self, a, b):
        return a - b


class MultiplyStrategy:
    def execute(self, a, b):
        return a * b


class DivideStrategy:
    def execute(self, a, b):
        if b == 0:
            raise ValueError("Cannot divide by zero.")
        return a / b


class PowerStrategy:
    def execute(self, a, b):
        return a ** b


class RootStrategy:
    def execute(self, a, b):
        if b == 0:
            raise ValueError("Root degree cannot be zero.")
        return a ** (1 / b)


class OperationFactory:
    @staticmethod
    def create_operation(operation_name):
        operation_name = operation_name.lower()

        operations = {
            "add": AddStrategy(),
            "subtract": SubtractStrategy(),
            "multiply": MultiplyStrategy(),
            "divide": DivideStrategy(),
            "power": PowerStrategy(),
            "root": RootStrategy(),
        }

        if operation_name not in operations:
            raise ValueError("Invalid operation.")

        return operations[operation_name]
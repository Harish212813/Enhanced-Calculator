from app.operations import OperationFactory

class Calculation:
    def __init__(self, operation, a, b):
        self.operation = operation
        self.a = a
        self.b = b

    def perform(self):
        strategy = OperationFactory.create_operation(self.operation)
        return strategy.execute(self.a, self.b)
# app/calculator_repl.py

from app.calculation import Calculation
from app.history import CalculationHistory
from app.input_validators import validate_number
from app.calculator_memento import HistoryCaretaker
from app.calculator_config import CalculatorConfig


class Calculator:
    def __init__(self):
        self.history = CalculationHistory()
        self.caretaker = HistoryCaretaker()
        self.config = CalculatorConfig()
        self.history_file = self.config.get_setting("history_file")

    def calculate(self, operation, a, b):
        self.caretaker.save_state(self.history.get_history())

        calculation = Calculation(operation, a, b)
        result = calculation.perform()

        self.history.add_calculation(operation, a, b, result)

        return result

    def show_history(self):
        return self.history.get_history()

    def clear_history(self):
        self.caretaker.save_state(self.history.get_history())
        self.history.clear_history()

    def undo(self):
        self.history.history = self.caretaker.undo(
            self.history.get_history()
        )

    def redo(self):
        self.history.history = self.caretaker.redo(
            self.history.get_history()
        )

    def save(self):
        self.history.save_to_csv(self.history_file)

    def load(self):
        self.history.load_from_csv(self.history_file)

    def help(self):
        return (
            "Commands: help, history, clear, undo, redo, "
            "save, load, exit\n"
            "Operations: add, subtract, multiply, divide, "
            "power, root"
        )


def main():
    calculator = Calculator()

    print("Enhanced Calculator")
    print("Type 'help' to see commands.")

    while True:
        operation = input(
            "\nEnter operation or command: "
        ).lower()

        if operation == "exit":
            break

        if operation == "help":
            print(calculator.help())
            continue

        if operation == "history":
            print(calculator.show_history())
            continue

        if operation == "clear":
            calculator.clear_history()
            print("History cleared.")
            continue

        if operation == "undo":
            calculator.undo()
            print("Undo completed.")
            continue

        if operation == "redo":
            calculator.redo()
            print("Redo completed.")
            continue

        if operation == "save":
            calculator.save()
            print("History saved.")
            continue

        if operation == "load":
            calculator.load()
            print("History loaded.")
            continue

        try:
            a = validate_number(input("Enter first number: "))
            b = validate_number(input("Enter second number: "))

            result = calculator.calculate(operation, a, b)

            print(f"Result: {result}")

        except Exception as e:
            print(f"Error: {e}")

    print("\nCalculation History:")
    print(calculator.show_history())


if __name__ == "__main__":  # pragma: no cover
    main()
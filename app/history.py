# app/history.py

import pandas as pd


class CalculationHistory:
    def __init__(self):
        self.history = pd.DataFrame(
            columns=["Operation", "A", "B", "Result"]
        )

    def add_calculation(self, operation, a, b, result):
        new_row = {
            "Operation": operation,
            "A": a,
            "B": b,
            "Result": result
        }

        self.history.loc[len(self.history)] = new_row

    def get_history(self):
        return self.history

    def clear_history(self):
        self.history = pd.DataFrame(
            columns=["Operation", "A", "B", "Result"]
        )

    def save_to_csv(self, filename):
        self.history.to_csv(filename, index=False)

    def load_from_csv(self, filename):
        self.history = pd.read_csv(filename)
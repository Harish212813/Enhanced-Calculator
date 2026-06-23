# app/observers.py


class CalculationObserver:
    def update(self, calculation):
        pass  # pragma: no cover


class LoggingObserver(CalculationObserver):
    def __init__(self):
        self.logs = []

    def update(self, calculation):
        self.logs.append(calculation)


class AutoSaveObserver(CalculationObserver):
    def __init__(self, history, filename):
        self.history = history
        self.filename = filename

    def update(self, calculation):
        self.history.save_to_csv(self.filename)
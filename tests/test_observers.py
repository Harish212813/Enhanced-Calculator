# tests/test_observers.py

import pandas as pd
from app.history import CalculationHistory
from app.observers import LoggingObserver, AutoSaveObserver


def test_logging_observer_adds_calculation():
    observer = LoggingObserver()

    calculation = {
        "operation": "add",
        "result": 5
    }

    observer.update(calculation)

    assert observer.logs == [calculation]


def test_auto_save_observer_saves_history(tmp_path):
    history = CalculationHistory()
    history.add_calculation("add", 2, 3, 5)

    file_path = tmp_path / "history.csv"

    observer = AutoSaveObserver(history, file_path)
    observer.update("calculation completed")

    saved = pd.read_csv(file_path)

    assert len(saved) == 1
    assert saved.iloc[0]["Operation"] == "add"
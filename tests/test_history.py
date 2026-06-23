# tests/test_history.py

import pandas as pd
from app.history import CalculationHistory


def test_history_starts_empty():
    history = CalculationHistory()

    assert history.get_history().empty


def test_add_calculation():
    history = CalculationHistory()

    history.add_calculation("add", 2, 3, 5)

    df = history.get_history()

    assert len(df) == 1
    assert df.iloc[0]["Operation"] == "add"
    assert df.iloc[0]["A"] == 2
    assert df.iloc[0]["B"] == 3
    assert df.iloc[0]["Result"] == 5


def test_add_multiple_calculations():
    history = CalculationHistory()

    history.add_calculation("add", 2, 3, 5)
    history.add_calculation("multiply", 4, 5, 20)

    df = history.get_history()

    assert len(df) == 2


def test_get_history_returns_dataframe():
    history = CalculationHistory()

    result = history.get_history()

    assert hasattr(result, "columns")


def test_clear_history():
    history = CalculationHistory()

    history.add_calculation("add", 2, 3, 5)

    history.clear_history()

    assert history.get_history().empty


def test_clear_history_keeps_columns():
    history = CalculationHistory()

    history.clear_history()

    expected_columns = [
        "Operation",
        "A",
        "B",
        "Result"
    ]

    assert list(history.get_history().columns) == expected_columns


def test_save_to_csv(tmp_path):
    history = CalculationHistory()
    history.add_calculation("add", 2, 3, 5)

    file_path = tmp_path / "history.csv"

    history.save_to_csv(file_path)

    saved = pd.read_csv(file_path)

    assert len(saved) == 1
    assert saved.iloc[0]["Operation"] == "add"


def test_load_from_csv(tmp_path):
    file_path = tmp_path / "history.csv"

    data = pd.DataFrame(
        [{"Operation": "multiply", "A": 4, "B": 5, "Result": 20}]
    )
    data.to_csv(file_path, index=False)

    history = CalculationHistory()
    history.load_from_csv(file_path)

    loaded = history.get_history()

    assert len(loaded) == 1
    assert loaded.iloc[0]["Operation"] == "multiply"
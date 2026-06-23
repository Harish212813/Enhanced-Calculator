# tests/test_calculator_memento.py

import pandas as pd
from app.calculator_memento import CalculatorMemento, HistoryCaretaker


def test_memento_stores_copy_of_history():
    history = pd.DataFrame(
        [{"Operation": "add", "A": 2, "B": 3, "Result": 5}]
    )

    memento = CalculatorMemento(history)

    saved = memento.get_saved_history()

    assert saved.equals(history)


def test_memento_returns_copy():
    history = pd.DataFrame(
        [{"Operation": "add", "A": 2, "B": 3, "Result": 5}]
    )

    memento = CalculatorMemento(history)

    saved = memento.get_saved_history()
    saved.loc[0, "Result"] = 100

    assert memento.get_saved_history().loc[0, "Result"] == 5


def test_caretaker_save_state():
    history = pd.DataFrame(
        [{"Operation": "add", "A": 2, "B": 3, "Result": 5}]
    )

    caretaker = HistoryCaretaker()
    caretaker.save_state(history)

    assert len(caretaker.undo_stack) == 1
    assert len(caretaker.redo_stack) == 0


def test_caretaker_undo_with_state():
    first = pd.DataFrame(
        [{"Operation": "add", "A": 2, "B": 3, "Result": 5}]
    )
    current = pd.DataFrame(
        [{"Operation": "multiply", "A": 4, "B": 5, "Result": 20}]
    )

    caretaker = HistoryCaretaker()
    caretaker.save_state(first)

    restored = caretaker.undo(current)

    assert restored.equals(first)
    assert len(caretaker.redo_stack) == 1


def test_caretaker_undo_empty_stack():
    current = pd.DataFrame(
        [{"Operation": "add", "A": 2, "B": 3, "Result": 5}]
    )

    caretaker = HistoryCaretaker()

    restored = caretaker.undo(current)

    assert restored.equals(current)


def test_caretaker_redo_with_state():
    first = pd.DataFrame(
        [{"Operation": "add", "A": 2, "B": 3, "Result": 5}]
    )
    current = pd.DataFrame(
        [{"Operation": "multiply", "A": 4, "B": 5, "Result": 20}]
    )

    caretaker = HistoryCaretaker()
    caretaker.save_state(first)
    restored = caretaker.undo(current)
    redone = caretaker.redo(restored)

    assert redone.equals(current)


def test_caretaker_redo_empty_stack():
    current = pd.DataFrame(
        [{"Operation": "add", "A": 2, "B": 3, "Result": 5}]
    )

    caretaker = HistoryCaretaker()

    restored = caretaker.redo(current)

    assert restored.equals(current)
# tests/test_calculator_config.py

import pytest
from app.calculator_config import CalculatorConfig


def test_default_history_file():
    config = CalculatorConfig()

    assert config.get_setting("history_file") == "history.csv"


def test_get_missing_setting_returns_none():
    config = CalculatorConfig()

    assert config.get_setting("missing_key") is None


def test_set_setting():
    config = CalculatorConfig()

    config.set_setting("history_file", "new_history.csv")

    assert config.get_setting("history_file") == "new_history.csv"


def test_set_new_setting():
    config = CalculatorConfig()

    config.set_setting("auto_save", True)

    assert config.get_setting("auto_save") is True


def test_set_empty_key():
    config = CalculatorConfig()

    with pytest.raises(ValueError):
        config.set_setting("", "value")
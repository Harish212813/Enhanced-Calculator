# tests/test_calculator_repl.py

from app.calculator_repl import main


def test_main_exit_immediately(monkeypatch, capsys):
    inputs = iter(["exit"])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    main()

    captured = capsys.readouterr()

    assert "Enhanced Calculator" in captured.out
    assert "Type 'help' to see commands." in captured.out
    assert "Calculation History:" in captured.out


def test_main_add_operation(monkeypatch, capsys):
    inputs = iter(["add", "2", "3", "exit"])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    main()

    captured = capsys.readouterr()

    assert "Result: 5.0" in captured.out
    assert "Calculation History:" in captured.out
    assert "add" in captured.out


def test_main_invalid_number(monkeypatch, capsys):
    inputs = iter(["add", "abc", "exit"])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    main()

    captured = capsys.readouterr()

    assert "Error: Invalid number entered." in captured.out


def test_main_invalid_operation(monkeypatch, capsys):
    inputs = iter(["wrong", "2", "3", "exit"])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    main()

    captured = capsys.readouterr()

    assert "Error: Invalid operation." in captured.out

def test_main_help(monkeypatch, capsys):
    inputs = iter(["help", "exit"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    main()

    captured = capsys.readouterr()
    assert "Commands:" in captured.out


def test_main_history(monkeypatch, capsys):
    inputs = iter(["history", "exit"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    main()

    captured = capsys.readouterr()
    assert "Calculation History:" in captured.out


def test_main_clear(monkeypatch, capsys):
    inputs = iter(["clear", "exit"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    main()

    captured = capsys.readouterr()
    assert "History cleared." in captured.out


def test_main_undo(monkeypatch, capsys):
    inputs = iter(["undo", "exit"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    main()

    captured = capsys.readouterr()
    assert "Undo completed." in captured.out


def test_main_redo(monkeypatch, capsys):
    inputs = iter(["redo", "exit"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    main()

    captured = capsys.readouterr()
    assert "Redo completed." in captured.out


def test_main_save(monkeypatch, capsys):
    inputs = iter(["save", "exit"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    main()

    captured = capsys.readouterr()
    assert "History saved." in captured.out


def test_main_load(monkeypatch, capsys):
    inputs = iter(["load", "exit"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    main()

    captured = capsys.readouterr()
    assert "History loaded." in captured.out
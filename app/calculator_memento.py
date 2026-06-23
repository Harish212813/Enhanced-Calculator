# app/calculator_memento.py


class CalculatorMemento:
    def __init__(self, history_snapshot):
        self.history_snapshot = history_snapshot.copy()

    def get_saved_history(self):
        return self.history_snapshot.copy()


class HistoryCaretaker:
    def __init__(self):
        self.undo_stack = []
        self.redo_stack = []

    def save_state(self, history):
        self.undo_stack.append(CalculatorMemento(history))
        self.redo_stack.clear()

    def undo(self, current_history):
        if not self.undo_stack:
            return current_history

        self.redo_stack.append(CalculatorMemento(current_history))
        return self.undo_stack.pop().get_saved_history()

    def redo(self, current_history):
        if not self.redo_stack:
            return current_history

        self.undo_stack.append(CalculatorMemento(current_history))
        return self.redo_stack.pop().get_saved_history()
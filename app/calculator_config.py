import os
from dotenv import load_dotenv


class CalculatorConfig:
    def __init__(self):
        load_dotenv()

        self.settings = {
            "history_file": os.getenv(
                "HISTORY_FILE",
                "history.csv"
            )
        }

    def get_setting(self, key):
        return self.settings.get(key)

    def set_setting(self, key, value):
        if not key:
            raise ValueError(
                "Configuration key cannot be empty."
            )

        self.settings[key] = value
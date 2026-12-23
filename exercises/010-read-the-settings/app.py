from pathlib import Path

import yaml

SETTINGS_PATH = Path(__file__).parent / "settings.yaml"


def load_settings(path):
    with open(path, encoding="utf-8") as file:
        return file.read()


def total_minutes(settings):
    # Your code here
    return None


def first_prize(settings):
    # Your code here
    return None


settings = load_settings(SETTINGS_PATH)
print(total_minutes(settings))
print(first_prize(settings))

from pathlib import Path

import yaml

SETTINGS_PATH = Path(__file__).parent / "settings.yaml"


def load_settings(path):
    with open(path, encoding="utf-8") as file:
        return yaml.safe_load(file)


def total_minutes(settings):
    return settings["rounds"] * settings["minutes_per_round"]


def first_prize(settings):
    return settings["prizes"]["first"]


settings = load_settings(SETTINGS_PATH)
print(total_minutes(settings))
print(first_prize(settings))

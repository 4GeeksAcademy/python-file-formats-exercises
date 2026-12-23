import importlib.util
import os

import pytest
import yaml

APP_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "app.py")


def load_app():
    """Load the student's app.py as a fresh module."""
    spec = importlib.util.spec_from_file_location("student_app", APP_PATH)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def get_function(name):
    function = getattr(load_app(), name, None)
    assert callable(function), f"Define a function called {name} in app.py"
    return function


OTHER = """
name: Quiz Morning
rounds: 3
minutes_per_round: 20
teams_allowed: false
languages: [French]
prizes:
  first: A mug
  second: A pen
"""


@pytest.fixture
def other_path(tmp_path):
    path = tmp_path / "other.yaml"
    path.write_text(OTHER, encoding="utf-8")
    return path


@pytest.mark.it("load_settings should return a dictionary, with each value in its type")
def test_load_settings(other_path):
    settings = get_function("load_settings")(other_path)
    assert isinstance(settings, dict), f"load_settings should return a dictionary, but it returned a {type(settings).__name__}"
    assert settings == yaml.safe_load(OTHER), f"load_settings returned {settings}"


@pytest.mark.it("total_minutes should multiply the rounds by the minutes of each round")
def test_total_minutes(other_path):
    result = get_function("total_minutes")(yaml.safe_load(OTHER))
    assert result == 60 and not isinstance(result, str), f"3 rounds of 20 minutes are 60, but it returned {result!r}"
    result = get_function("total_minutes")({"rounds": 2, "minutes_per_round": 7})
    assert result == 14, f"2 rounds of 7 minutes are 14, but it returned {result!r}"


@pytest.mark.it("first_prize should return the first prize")
def test_first_prize():
    result = get_function("first_prize")(yaml.safe_load(OTHER))
    assert result == "A mug", f"Expected 'A mug', but it returned {result!r}"


@pytest.mark.it("The program should print 60 and Dinner for two")
def test_output(capsys):
    load_app()
    lines = [line.strip() for line in capsys.readouterr().out.splitlines() if line.strip()]
    assert lines == ["60", "Dinner for two"], f"The program printed {lines}"

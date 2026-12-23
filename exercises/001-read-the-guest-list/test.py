import importlib.util
import os
import sys
from pathlib import Path

import pytest

APP_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "app.py")


def load_app():
    """Load the student's app.py as a fresh module."""
    spec = importlib.util.spec_from_file_location("student_app", APP_PATH)
    module = importlib.util.module_from_spec(spec)
    sys.modules["student_app"] = module
    spec.loader.exec_module(module)
    return module


def get_function(name):
    function = getattr(load_app(), name, None)
    assert callable(function), f"Define a function called {name} in app.py"
    return function


FOLDER = Path(__file__).resolve().parent
GUESTS = "Ana Torres\n  José Núñez\n\nMei Lin   \n\nOmar Diaz\n"


def check_guests(path, expected):
    result = get_function("read_guests")(path)
    assert result is not None, "read_guests returned None. Did you forget the return statement?"
    assert result == expected, f"Expected {expected}, but it returned {result!r}"


@pytest.mark.it("read_guests should return the four names of guests.txt")
def test_guests():
    check_guests(FOLDER / "guests.txt", ["Ana Torres", "José Núñez", "Mei Lin", "Omar Diaz"])


@pytest.mark.it("read_guests should work with other files")
def test_other_file(tmp_path):
    path = tmp_path / "other.txt"
    path.write_text("\n   \nŁukasz\n\tZoë Bell\n\nIvo", encoding="utf-8")
    check_guests(path, ["Łukasz", "Zoë Bell", "Ivo"])


@pytest.mark.it("read_guests should return an empty list when the file is empty")
def test_empty_file(tmp_path):
    path = tmp_path / "empty.txt"
    path.write_text("", encoding="utf-8")
    check_guests(path, [])


@pytest.mark.it("guests.txt should not change")
def test_input_is_the_same():
    get_function("read_guests")(FOLDER / "guests.txt")
    assert (FOLDER / "guests.txt").read_text(encoding="utf-8") == GUESTS, "guests.txt changed. Only read it"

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


OUTPUT_PATH = Path(__file__).resolve().parent / "packing.txt"


def read_lines(path):
    assert path.exists(), f"The program did not create {path.name}"
    return path.read_text(encoding="utf-8").splitlines()


@pytest.mark.it("The program should create packing.txt with the three lines")
def test_packing_list():
    OUTPUT_PATH.unlink(missing_ok=True)
    load_app()
    lines = read_lines(OUTPUT_PATH)
    expected = ["- Passport", "- Phone charger", "- Sun cream"]
    assert lines == expected, f"Expected the lines {expected}, but the file has {lines}"


@pytest.mark.it("Running the program twice should not repeat the lines")
def test_run_twice():
    load_app()
    load_app()
    lines = read_lines(OUTPUT_PATH)
    assert len(lines) == 3, f"After running it twice, the file has {len(lines)} lines. Open it with \"w\""


@pytest.mark.it("save_packing_list should work with other things and another path")
def test_other_items(tmp_path):
    path = tmp_path / "beach.txt"
    get_function("save_packing_list")(["Bañador", "Towel"], path)
    lines = read_lines(path)
    assert lines == ["- Bañador", "- Towel"], f"Expected ['- Bañador', '- Towel'], but the file has {lines}"

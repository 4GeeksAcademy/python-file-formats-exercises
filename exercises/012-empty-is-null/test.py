import csv
import importlib.util
import json
from pathlib import Path

import pytest

FOLDER = Path(__file__).resolve().parent
INPUT_PATH = FOLDER / "plants.csv"
OUTPUT_PATH = FOLDER / "plants.json"


def run_app():
    """Delete the previous output and run the student's app.py."""
    OUTPUT_PATH.unlink(missing_ok=True)
    spec = importlib.util.spec_from_file_location("student_app", FOLDER / "app.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def read_output():
    run_app()
    assert OUTPUT_PATH.exists(), "The program did not create plants.json next to app.py"
    with open(OUTPUT_PATH, encoding="utf-8") as file:
        text = file.read()
    try:
        return json.loads(text)
    except json.JSONDecodeError as error:
        pytest.fail(f"plants.json is not valid JSON: {error}")


ROWS = [
    {"name": "Ficus", "height_cm": "120", "last_watered": "2026-04-02"},
    {"name": "Cactus", "height_cm": "", "last_watered": "2026-03-15"},
    {"name": "Mint", "height_cm": "18", "last_watered": ""},
    {"name": "Fern", "height_cm": "", "last_watered": ""},
]
PLANTS = [
    {"name": "Ficus", "height_cm": 120, "last_watered": "2026-04-02"},
    {"name": "Cactus", "height_cm": None, "last_watered": "2026-03-15"},
    {"name": "Mint", "height_cm": 18, "last_watered": None},
    {"name": "Fern", "height_cm": None, "last_watered": None},
]


@pytest.mark.it("The empty cells should be null in plants.json")
def test_empty_values():
    for expected, plant in zip(PLANTS, read_output()):
        for key in ("height_cm", "last_watered"):
            if expected[key] is None:
                assert plant[key] is None, f"{key} of {plant['name']} should be null, but it is {plant[key]!r}"


@pytest.mark.it("The heights should be whole numbers, not text")
def test_heights_are_numbers():
    heights = [plant["height_cm"] for plant in read_output() if plant["name"] in ("Ficus", "Mint")]
    assert heights == [120, 18], f"The heights of Ficus and Mint should be [120, 18], but they are {heights}"


@pytest.mark.it("plants.json should keep the 4 plants and their other values")
def test_content():
    data = read_output()
    assert data == PLANTS, f"Expected {PLANTS}, but plants.json has {data}"


@pytest.mark.it("clean_plant should return a new dictionary, without changing the row")
def test_row_does_not_change():
    row = {"name": "Basil", "height_cm": "", "last_watered": ""}
    result = run_app().clean_plant(row)
    assert result == {"name": "Basil", "height_cm": None, "last_watered": None}, f"clean_plant returned {result}"
    assert row == {"name": "Basil", "height_cm": "", "last_watered": ""}, "clean_plant changed the row it received"


@pytest.mark.it("The program should not change plants.csv")
def test_input_is_the_same():
    run_app()
    with open(INPUT_PATH, encoding="utf-8", newline="") as file:
        assert list(csv.DictReader(file)) == ROWS, "plants.csv changed. Only write in plants.json"

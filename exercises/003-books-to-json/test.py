import csv
import importlib.util
import json
from pathlib import Path

import pytest

FOLDER = Path(__file__).resolve().parent
INPUT_PATH = FOLDER / "books.csv"
OUTPUT_PATH = FOLDER / "books.json"


def run_app():
    """Delete the previous output and run the student's app.py."""
    OUTPUT_PATH.unlink(missing_ok=True)
    spec = importlib.util.spec_from_file_location("student_app", FOLDER / "app.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)


def read_output():
    run_app()
    assert OUTPUT_PATH.exists(), "The program did not create books.json next to app.py"
    with open(OUTPUT_PATH, encoding="utf-8") as file:
        text = file.read()
    try:
        return json.loads(text)
    except json.JSONDecodeError as error:
        pytest.fail(f"books.json is not valid JSON: {error}")


BOOKS = [
    {"title": "The Quiet Harbor", "author": "Nora Vidal", "language": "English"},
    {"title": "La última estación", "author": "Iván Peña", "language": "Spanish"},
    {"title": "Salt, Wind and Stone", "author": "Maya Osei", "language": "English"},
]


@pytest.mark.it("The program should create books.json with a list of 3 books")
def test_creates_file():
    data = read_output()
    assert isinstance(data, list), f"books.json should have a list, but it has a {type(data).__name__}"
    assert len(data) == 3, f"There should be 3 books, but there are {len(data)}"


@pytest.mark.it("Each book should keep its title, author and language")
def test_content():
    for expected, book in zip(BOOKS, read_output()):
        assert book == expected, f"Expected {expected}, but found {book}"


@pytest.mark.it("The program should not change books.csv")
def test_input_is_the_same():
    run_app()
    with open(INPUT_PATH, encoding="utf-8", newline="") as file:
        assert list(csv.DictReader(file)) == BOOKS, "books.csv changed. Only write in books.json"

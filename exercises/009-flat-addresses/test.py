import csv
import importlib.util
import shutil
from pathlib import Path

import pytest

FOLDER = Path(__file__).resolve().parent
OUTPUT = "customers.csv"
INPUTS = {'customers.json': '[\n'
                   '  {"name": "Ana Torres", "address": {"street": "Sol 4", "city": "Madrid"}},\n'
                   '  {"name": "Luis Reyes", "address": {"city": "Medellín", "street": "Calle 10, 25"}},\n'
                   '  {"name": "Mei Lin"}\n'
                   ']\n'}
EXPECTED = [['name', 'street', 'city'],
 ['Ana Torres', 'Sol 4', 'Madrid'],
 ['Luis Reyes', 'Calle 10, 25', 'Medellín'],
 ['Mei Lin', '', '']]
OTHER_INPUTS = {'customers.json': '[{"name": "Eva"}, {"name": "Tom", "address": {"street": "Main 1", "city": "Dublin"}}]\n'}
OTHER_EXPECTED = [['name', 'street', 'city'], ['Eva', '', ''], ['Tom', 'Main 1', 'Dublin']]


def run_app(folder):
    """Delete the previous output, run app.py in a folder and return the path of the new output."""
    output = folder / OUTPUT
    output.unlink(missing_ok=True)
    spec = importlib.util.spec_from_file_location("student_app", folder / "app.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    assert output.exists(), f"The program did not create {OUTPUT} next to app.py"
    return output


def run_with(folder, inputs):
    """Run a copy of app.py with other input files."""
    shutil.copy(FOLDER / "app.py", folder)
    for name, text in inputs.items():
        (folder / name).write_text(text, encoding="utf-8")
    return run_app(folder)


def check(path, expected):
    """Compare the columns and the rows. The first row has the names of the columns."""
    with open(path, encoding="utf-8", newline="") as file:
        rows = [row for row in csv.reader(file) if row]
    assert rows, f"{OUTPUT} is empty"
    assert rows[0] == expected[0], f"The first line should have the columns {expected[0]}, but it has {rows[0]}"
    assert len(rows) == len(expected), f"{OUTPUT} should have {len(expected) - 1} rows after the header, but it has {len(rows) - 1}"
    for row, expected_row in zip(rows, expected):
        assert row == expected_row, f"Expected the row {expected_row}, but found {row}"


@pytest.mark.it("The program should create customers.csv")
def test_creates_file():
    run_app(FOLDER)


@pytest.mark.it("customers.csv should have the expected data")
def test_content():
    check(run_app(FOLDER), EXPECTED)


@pytest.mark.it("The program should also work with other data")
def test_other_data(tmp_path):
    check(run_with(tmp_path, OTHER_INPUTS), OTHER_EXPECTED)


@pytest.mark.it("The program should not change the original data")
def test_inputs_are_the_same():
    run_app(FOLDER)
    for name, text in INPUTS.items():
        assert (FOLDER / name).read_text(encoding="utf-8") == text, f"{name} changed. Only write in {OUTPUT}"

import importlib.util
import json
import shutil
from pathlib import Path

import pytest

FOLDER = Path(__file__).resolve().parent
OUTPUT = "products.json"
INPUTS = {'products.csv': 'name,price,units\n'
                 'Olive oil,8.95,12\n'
                 '"Rice, 1 kg",2.10,40\n'
                 'Jalapeño sauce,4.50,7\n'
                 'Coffee,6,15\n'}
EXPECTED = [{'name': 'Olive oil', 'price': 8.95, 'units': 12},
 {'name': 'Rice, 1 kg', 'price': 2.1, 'units': 40},
 {'name': 'Jalapeño sauce', 'price': 4.5, 'units': 7},
 {'name': 'Coffee', 'price': 6.0, 'units': 15}]
OTHER_INPUTS = {'products.csv': 'name,price,units\nTea,3.25,0\n'}
OTHER_EXPECTED = [{'name': 'Tea', 'price': 3.25, 'units': 0}]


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


def read_output(path):
    with open(path, encoding="utf-8") as file:
        text = file.read()
    try:
        return json.loads(text)
    except json.JSONDecodeError as error:
        pytest.fail(f"{OUTPUT} is not valid JSON: {error}")


def check(path, expected):
    data = read_output(path)
    # json.dumps also compares the types: 1, 1.0, true and "1" are different
    if json.dumps(data, sort_keys=True) == json.dumps(expected, sort_keys=True):
        return
    assert type(data) is type(expected), f"{OUTPUT} should have a {type(expected).__name__}, but it has a {type(data).__name__}"
    assert len(data) == len(expected), f"{OUTPUT} should have {len(expected)} elements, but it has {len(data)}"
    keys = range(len(expected)) if isinstance(expected, list) else expected
    for key in keys:
        found = data[key] if isinstance(expected, list) or key in data else "nothing"
        assert json.dumps(found, sort_keys=True) == json.dumps(expected[key], sort_keys=True), f"Expected {expected[key]!r}, but found {found!r}"


@pytest.mark.it("The program should create products.json")
def test_creates_file():
    run_app(FOLDER)


@pytest.mark.it("products.json should have the expected data")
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

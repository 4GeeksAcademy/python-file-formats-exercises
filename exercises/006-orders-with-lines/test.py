import importlib.util
import json
import shutil
from pathlib import Path

import pytest

FOLDER = Path(__file__).resolve().parent
OUTPUT = "orders.json"
INPUTS = {'order_lines.csv': 'order,customer,product,quantity\n'
                    'A-10,Ana,Notebook,2\n'
                    'A-10,Ana,Pen,5\n'
                    'A-11,Luis,"Lamp, white",1\n'
                    'A-10,Ana,Eraser,1\n'
                    'A-12,Ana,Backpack,1\n'
                    'A-11,Luis,Light bulb,3\n'}
EXPECTED = [{'order': 'A-10',
  'customer': 'Ana',
  'lines': [{'product': 'Notebook', 'quantity': 2},
            {'product': 'Pen', 'quantity': 5},
            {'product': 'Eraser', 'quantity': 1}]},
 {'order': 'A-11',
  'customer': 'Luis',
  'lines': [{'product': 'Lamp, white', 'quantity': 1}, {'product': 'Light bulb', 'quantity': 3}]},
 {'order': 'A-12', 'customer': 'Ana', 'lines': [{'product': 'Backpack', 'quantity': 1}]}]
OTHER_INPUTS = {'order_lines.csv': 'order,customer,product,quantity\nZ-2,Eva,Tea,1\nZ-1,Eva,Cup,4\nZ-2,Eva,Tea,2\n'}
OTHER_EXPECTED = [{'order': 'Z-2',
  'customer': 'Eva',
  'lines': [{'product': 'Tea', 'quantity': 1}, {'product': 'Tea', 'quantity': 2}]},
 {'order': 'Z-1', 'customer': 'Eva', 'lines': [{'product': 'Cup', 'quantity': 4}]}]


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


@pytest.mark.it("The program should create orders.json")
def test_creates_file():
    run_app(FOLDER)


@pytest.mark.it("orders.json should have the expected data")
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

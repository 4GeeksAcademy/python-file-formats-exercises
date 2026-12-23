import importlib.util
import json
import shutil
from pathlib import Path

import pytest

FOLDER = Path(__file__).resolve().parent
OUTPUT = "final_prices.json"
INPUTS = {'tickets.csv': 'name,type,price\n'
                'General ticket,adult,12.00\n'
                'Student ticket,student,8.00\n'
                '"Guided tour, 1 hour",adult,18.50\n'
                'Retired ticket,senior,9.00\n',
 'settings.yaml': "# Change the discount here. The program doesn't need changes\n"
                  'discount_percent: 25\n'
                  'discounted_types:\n'
                  '  - student\n'
                  '  - senior\n'}
EXPECTED = [{'name': 'General ticket', 'final_price': 12.0},
 {'name': 'Student ticket', 'final_price': 6.0},
 {'name': 'Guided tour, 1 hour', 'final_price': 18.5},
 {'name': 'Retired ticket', 'final_price': 6.75}]
OTHER_INPUTS = {'tickets.csv': 'name,type,price\n'
                'General ticket,adult,12.00\n'
                'Student ticket,student,8.00\n'
                '"Guided tour, 1 hour",adult,18.50\n'
                'Retired ticket,senior,9.00\n',
 'settings.yaml': 'discount_percent: 50\ndiscounted_types: [adult]\n'}
OTHER_EXPECTED = [{'name': 'General ticket', 'final_price': 6.0},
 {'name': 'Student ticket', 'final_price': 8.0},
 {'name': 'Guided tour, 1 hour', 'final_price': 9.25},
 {'name': 'Retired ticket', 'final_price': 9.0}]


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


@pytest.mark.it("The program should create final_prices.json")
def test_creates_file():
    run_app(FOLDER)


@pytest.mark.it("final_prices.json should have the expected data")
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

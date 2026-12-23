import importlib.util
import json
import shutil
from pathlib import Path

import pytest

FOLDER = Path(__file__).resolve().parent
OUTPUT = "stores.json"
INPUTS = {'stores.csv': 'store,postal_code,bikes\nBarcelona,08001,0\nMadrid,28004,\nMálaga,29012,14\n'}
EXPECTED = [{'store': 'Barcelona', 'postal_code': '08001', 'bikes': 0},
 {'store': 'Madrid', 'postal_code': '28004', 'bikes': None},
 {'store': 'Málaga', 'postal_code': '29012', 'bikes': 14}]
OTHER_INPUTS = {'stores.csv': 'store,postal_code,bikes\nVitoria,01001,\nLugo,27001,0\n'}
OTHER_EXPECTED = [{'store': 'Vitoria', 'postal_code': '01001', 'bikes': None},
 {'store': 'Lugo', 'postal_code': '27001', 'bikes': 0}]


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


@pytest.mark.it("The program should create stores.json")
def test_creates_file():
    run_app(FOLDER)


@pytest.mark.it("stores.json should have the expected data")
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

import os
import re
import runpy

import pytest

APP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "app.py")


def source():
    """Return the code of app.py without comments."""
    with open(APP, encoding="utf-8") as file:
        return re.sub(r"#.*", "", file.read())


def run():
    """Execute app.py from scratch and return its variables."""
    return runpy.run_path(APP)


@pytest.mark.it("The function sort_odd_even should exist")
def test_function_exists():
    assert callable(run().get("sort_odd_even"))


@pytest.mark.it("The function should return a single list with the odd numbers first")
def test_returned_value():
    assert run()["sort_odd_even"]([1, 2, 33, 10, 20, 4]) == [1, 33, 2, 10, 20, 4]


@pytest.mark.it("Print the sorted list")
def test_output(capsys):
    run()
    assert '[85, 59, 37, 25, 5, 81, 41, 55, 4, 80, 64, 66, 20, 64, 22, 76, 76, 96, 2, 68]\n' in capsys.readouterr().out


@pytest.mark.it("Use a for loop")
def test_use_for():
    assert re.search(r"\bfor\b", source())


@pytest.mark.it("Use an if statement")
def test_use_if():
    assert re.search(r"\bif\b", source())

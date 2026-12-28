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


@pytest.mark.it("The function max_integer should exist")
def test_function_exists():
    assert callable(run().get("max_integer"))


@pytest.mark.it("The function should return the maximum number of the list")
def test_returned_value():
    assert run()["max_integer"]([43, 23, 6, 87, 5435, 63, 346]) == 5435


@pytest.mark.it("The function should return the maximum number of the list (testing with different values)")
def test_returned_value_2():
    assert run()["max_integer"]([43, 23, 8733, 99999, 3]) == 99999


@pytest.mark.it("The function should work with negative numbers")
def test_negative_numbers():
    assert run()["max_integer"]([-8, -3, -20]) == -3


@pytest.mark.it("Use a for loop")
def test_use_for():
    assert re.search(r"\bfor\b", source())


@pytest.mark.it("Use an if statement")
def test_use_if():
    assert re.search(r"\bif\b", source())

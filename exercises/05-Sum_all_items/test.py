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


@pytest.mark.it("Print the sum in the console")
def test_output(capsys):
    run()
    assert '925960\n' in capsys.readouterr().out


@pytest.mark.it("The function sum_all_values should return the sum of the list")
def test_returned_value():
    assert run()["sum_all_values"]([1, 2, 3]) == 6


@pytest.mark.it("Use a for loop")
def test_use_for():
    assert re.search(r"\bfor\b", source())

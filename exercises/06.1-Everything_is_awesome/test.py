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


@pytest.mark.it("Print the new list")
def test_output(capsys):
    run()
    assert "[1, 'Yahoo', 'Yahoo', 'Yahoo', 1, 'Yahoo', 'Yahoo', 'Yahoo', 1, 1]\n" in capsys.readouterr().out


@pytest.mark.it("The function should replace each 0 with 'Yahoo'")
def test_returned_value():
    assert run()["my_function"]([0, 0, 1, 1, 0]) == ["Yahoo", "Yahoo", 1, 1, "Yahoo"]


@pytest.mark.it("Use a for loop")
def test_use_for():
    assert re.search(r"\bfor\b", source())


@pytest.mark.it("Use an if statement")
def test_use_if():
    assert re.search(r"\bif\b", source())

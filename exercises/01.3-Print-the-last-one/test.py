import os
import re
import runpy

import pytest

APP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "app.py")


def run():
    """Execute app.py from scratch and return its variables."""
    return runpy.run_path(APP)


@pytest.mark.it("Create a variable called 'the_last_one'")
def test_variable_exists():
    assert "the_last_one" in run()


@pytest.mark.it("Assign the last element of the list to the variable")
def test_last_element():
    # The list is random, so it is checked several times
    for _ in range(10):
        variables = run()
        assert variables["the_last_one"] == variables["my_stupid_list"][-1]


@pytest.mark.it("Print the last element")
def test_output(capsys):
    last = run()["my_stupid_list"][-1]
    assert re.search(rf"\b{last}\b", capsys.readouterr().out)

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


@pytest.mark.it("The variable new_list should contain only the items of type dict and list")
def test_new_list():
    assert run().get("new_list") == [[2, 1], {"name": "juan"}]


@pytest.mark.it("Use a for loop")
def test_use_for():
    assert re.search(r"\bfor\b", source())


@pytest.mark.it("Use an if statement")
def test_use_if():
    assert re.search(r"\bif\b", source())


@pytest.mark.it("Print the variable new_list")
def test_output(capsys):
    run()
    assert "[[2, 1], {'name': 'juan'}]\n" in capsys.readouterr().out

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


@pytest.mark.it("Print the new list with 'wiki' for each 1 and 'woko' for each 0")
def test_output(capsys):
    run()
    assert "['woko', 'wiki', 'woko', 'woko', 'wiki', 'wiki', 'wiki', 'woko', 'woko', 'wiki', 'woko', 'wiki', 'wiki', 'woko', 'woko', 'woko', 'woko', 'woko', 'woko', 'woko', 'woko', 'wiki', 'woko', 'woko', 'woko', 'woko', 'wiki']\n" in capsys.readouterr().out


@pytest.mark.it("Use the function map()")
def test_use_map():
    assert re.search(r"\bmap\s*\(", source())


@pytest.mark.it("Use a conditional")
def test_use_if():
    assert re.search(r"\bif\b", source())

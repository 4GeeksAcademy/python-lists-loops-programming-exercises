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


@pytest.mark.it("Print the values converted to Fahrenheit")
def test_output(capsys):
    run()
    assert '[28.4, 93.2, 132.8, 14.0]\n' in capsys.readouterr().out


@pytest.mark.it("Use the function map()")
def test_use_map():
    assert re.search(r"\bmap\s*\(", source())

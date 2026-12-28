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


@pytest.mark.it("Print the average value of the list")
def test_output(capsys):
    run()
    assert '27278.8125' in capsys.readouterr().out


@pytest.mark.it("Use a for loop")
def test_use_for():
    assert re.search(r"\bfor\b", source())

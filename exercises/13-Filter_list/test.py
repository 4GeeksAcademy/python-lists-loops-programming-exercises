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


@pytest.mark.it("Print only the numbers greater than 10")
def test_output(capsys):
    run()
    assert '[23, 12, 35, 54, 21, 534, 23, 42]\n' in capsys.readouterr().out


@pytest.mark.it("Use the function filter()")
def test_use_filter():
    assert re.search(r"\bfilter\s*\(", source())

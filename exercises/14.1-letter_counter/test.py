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


@pytest.mark.it("Count the letters, ignoring spaces and capitalization")
def test_count():
    expected = {
        "l": 6, "o": 6, "r": 14, "e": 18, "m": 7, "i": 19, "p": 4, "s": 14, "u": 14,
        "d": 4, "t": 16, "a": 8, "c": 11, "n": 10, "g": 3, "b": 4, "q": 1, "v": 1,
    }
    assert run()["counts"] == expected


@pytest.mark.it("Print the result")
def test_output(capsys):
    counts = run()["counts"]
    assert str(counts) in capsys.readouterr().out


@pytest.mark.it("Use a for loop")
def test_use_for():
    assert re.search(r"\bfor\b", source())

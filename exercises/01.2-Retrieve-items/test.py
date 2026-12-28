import os
import re
import runpy

import pytest

APP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "app.py")


def run():
    """Execute app.py from scratch and return its variables."""
    return runpy.run_path(APP)


@pytest.mark.it("Print the 1st element of the list")
def test_first_element(capsys):
    run()
    assert re.search(r"\b4\b", capsys.readouterr().out)


@pytest.mark.it("Print the 4th element of the list")
def test_fourth_element(capsys):
    run()
    assert re.search(r"\b43\b", capsys.readouterr().out)

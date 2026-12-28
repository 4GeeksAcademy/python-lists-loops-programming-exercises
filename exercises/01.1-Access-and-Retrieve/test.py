import os
import runpy

import pytest

APP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "app.py")


def run():
    """Execute app.py from scratch and return its variables."""
    return runpy.run_path(APP)


@pytest.mark.it("Print the 3rd item of my_list")
def test_third_item(capsys):
    run()
    assert "tuesday" in capsys.readouterr().out


@pytest.mark.it("Set to None the position where thursday is located")
def test_thursday_is_none():
    assert run()["my_list"] == ["sunday", "monday", "tuesday", "wednesday", None, "friday", "saturday"]


@pytest.mark.it("Print the position where thursday was located")
def test_print_none(capsys):
    run()
    assert "None" in capsys.readouterr().out

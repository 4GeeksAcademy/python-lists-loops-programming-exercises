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


@pytest.mark.it("The function multiply_by_three should exist")
def test_function_exists():
    assert callable(run().get("multiply_by_three"))


@pytest.mark.it("The variable new_list should contain each number multiplied by 3")
def test_new_list():
    assert list(run()["new_list"]) == [69, 702, 1035, 13068702, 729, 129, 168, 6]


@pytest.mark.it("Print the new list")
def test_output(capsys):
    run()
    assert '[69, 702, 1035, 13068702, 729, 129, 168, 6]\n' in capsys.readouterr().out


@pytest.mark.it("Use the function map()")
def test_use_map():
    assert re.search(r"\bmap\s*\(", source())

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


@pytest.mark.it("The variable new_list should contain the items of sample_list in reverse order")
def test_new_list():
    assert run().get("new_list") == [60, 32, 5, 23, 87, 67, 45]


@pytest.mark.it("Use a loop")
def test_use_loop():
    assert re.search(r"\b(?:for|while)\b", source())


@pytest.mark.it("Print new_list on the console")
def test_output(capsys):
    run()
    assert '[60, 32, 5, 23, 87, 67, 45]\n' in capsys.readouterr().out

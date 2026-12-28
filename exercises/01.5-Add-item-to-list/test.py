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


@pytest.mark.it("Use a for loop to repeat the action 10 times")
def test_use_for():
    assert re.search(r"\bfor\b", source())


@pytest.mark.it("Use the function randint() to get the random numbers")
def test_use_randint():
    assert re.search(r"\brandint\s*\(", source())


@pytest.mark.it("The list my_list should end with 15 items: the 5 original ones and 10 new integers")
def test_list_items():
    my_list = run()["my_list"]
    assert len(my_list) == 15
    assert my_list[:5] == [4, 5, 734, 43, 45]
    assert all(isinstance(number, int) for number in my_list)

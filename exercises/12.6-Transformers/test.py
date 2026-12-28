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


@pytest.mark.it("The function data_transformer should exist")
def test_function_exists():
    assert callable(run().get("data_transformer"))


@pytest.mark.it("The function should return the full name of each user")
def test_returned_value():
    assert run()["data_transformer"]([{"name": "Mario", "last_name": "Montes"}, {"name": "Bobby", "last_name": "Mc birth"}]) == ["Mario Montes", "Bobby Mc birth"]


@pytest.mark.it("The function should return the full name of each user (testing with different values)")
def test_returned_value_2():
    assert run()["data_transformer"]([{"name": "Lebron", "last_name": "James"}]) == ["Lebron James"]


@pytest.mark.it("Use the function map()")
def test_use_map():
    assert re.search(r"\bmap\s*\(", source())

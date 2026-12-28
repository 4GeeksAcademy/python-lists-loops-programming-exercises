import os
import runpy

import pytest

APP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "app.py")


def run():
    """Execute app.py from scratch and return its variables."""
    return runpy.run_path(APP)


@pytest.mark.it("The function get_parking_lot should exist")
def test_function_exists():
    assert callable(run().get("get_parking_lot"))


@pytest.mark.it("The function should return a dictionary with the correct values")
def test_returned_value():
    assert run()["get_parking_lot"]([[1, 1, 1], [0, 0, 0], [1, 1, 2]]) == {"total_slots": 6, "available_slots": 1, "occupied_slots": 5}


@pytest.mark.it("The function should return a dictionary with the correct values (testing with different values)")
def test_returned_value_2():
    assert run()["get_parking_lot"]([[1, 2, 1, 0], [0, 1, 0, 2], [1, 0, 1, 1]]) == {"total_slots": 8, "available_slots": 2, "occupied_slots": 6}

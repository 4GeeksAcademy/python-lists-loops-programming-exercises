import os
import re
import runpy

import pytest

APP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "app.py")


def run():
    """Execute app.py from scratch and return its variables."""
    return runpy.run_path(APP)


@pytest.mark.it("The function matrix_builder should exist")
def test_function_exists():
    assert callable(run().get("matrix_builder"))


@pytest.mark.it("The function should return a square matrix filled with 1s")
def test_returned_value():
    assert run()["matrix_builder"](4) == [[1, 1, 1, 1]] * 4


@pytest.mark.it("The function should return a square matrix filled with 1s (testing with different values)")
def test_returned_value_2():
    assert run()["matrix_builder"](2) == [[1, 1], [1, 1]]


@pytest.mark.it("Print the matrix on the console")
def test_output(capsys):
    run()
    assert re.search(r"\[\s*\[\s*1", capsys.readouterr().out)

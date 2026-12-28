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


@pytest.mark.it("The second element of the list should be 'Steven'")
def test_second_element():
    assert run()["names"][1] == "Steven"


@pytest.mark.it("The last element of the list should be 'Pepe'")
def test_last_element():
    assert run()["names"][-1] == "Pepe"


@pytest.mark.it("The first element should be the third element concatenated to the fifth one")
def test_first_element():
    assert run()["names"][0] == "RuthPedro"


@pytest.mark.it("Use a for loop")
def test_use_for():
    assert re.search(r"\bfor\b", source())


@pytest.mark.it("Print the list from the end to the beginning")
def test_output(capsys):
    run()
    assert 'Pepe\nBart\nCesco\nFernando\nLou\nMaria\nPedro\nLebron\nRuth\nSteven\nRuthPedro\n' in capsys.readouterr().out

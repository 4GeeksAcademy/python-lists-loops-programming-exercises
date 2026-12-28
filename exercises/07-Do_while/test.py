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


@pytest.mark.it("Print the numbers from 20 to 1, with ! in the multiples of 5, and LIFTOFF at the end")
def test_output(capsys):
    run()
    assert '20!\n19\n18\n17\n16\n15!\n14\n13\n12\n11\n10!\n9\n8\n7\n6\n5!\n4\n3\n2\n1\nLIFTOFF\n' in capsys.readouterr().out


@pytest.mark.it("Use a while loop")
def test_use_while():
    assert re.search(r"\bwhile\b", source())


@pytest.mark.it("Use an if statement")
def test_use_if():
    assert re.search(r"\bif\b", source())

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


@pytest.mark.it("Print the chosen colors wrapped in a <li> tag")
def test_output(capsys):
    run()
    assert "['<li>Red</li>', '<li>Orange</li>', '<li>Pink</li>', '<li>Violet</li>']\n" in capsys.readouterr().out


@pytest.mark.it("The function generate_li should exist")
def test_generate_li_exists():
    assert callable(run().get("generate_li"))


@pytest.mark.it("The function filter_colors should exist")
def test_filter_colors_exists():
    assert callable(run().get("filter_colors"))


@pytest.mark.it("Use the function filter()")
def test_use_filter():
    assert re.search(r"\bfilter\s*\(", source())


@pytest.mark.it("Use the function map()")
def test_use_map():
    assert re.search(r"\bmap\s*\(", source())

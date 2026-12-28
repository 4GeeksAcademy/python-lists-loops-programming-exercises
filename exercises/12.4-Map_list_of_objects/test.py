import datetime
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


@pytest.mark.it("Each item of the list should have the name and the age of the person")
def test_greetings(capsys):
    birth_dates = {
        "Joe": datetime.date(1986, 10, 24),
        "Bob": datetime.date(1975, 5, 24),
        "Erika": datetime.date(1989, 6, 12),
        "Dylan": datetime.date(1999, 12, 14),
        "Steve": datetime.date(2003, 4, 24),
    }
    today = datetime.date.today()
    expected = []
    for name, birth in birth_dates.items():
        age = today.year - birth.year - ((today.month, today.day) < (birth.month, birth.day))
        expected.append(f"Hello, my name is {name} and I am {age} years old")
    run()
    assert str(expected) in capsys.readouterr().out


@pytest.mark.it("Use the function map()")
def test_use_map():
    assert re.search(r"\bmap\s*\(", source())

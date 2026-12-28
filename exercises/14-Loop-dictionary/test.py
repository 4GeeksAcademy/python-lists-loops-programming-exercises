import ast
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


@pytest.mark.it("The dictionary should contain the three new translations")
def test_translations():
    assert run()["spanish_translations"] == {
        "dog": "perro",
        "house": "casa",
        "cat": "gato",
        "love": "amor",
        "code": "codigo",
        "smart": "inteligente",
    }


@pytest.mark.it("Add the translations programmatically, without editing the original dictionary")
def test_original_dictionary():
    dictionaries = [node for node in ast.walk(ast.parse(source())) if isinstance(node, ast.Dict)]
    assert len(dictionaries[0].keys) == 3


@pytest.mark.it("Print the dictionary with the new translations")
def test_output(capsys):
    variables = run()
    assert str(variables["spanish_translations"]) in capsys.readouterr().out

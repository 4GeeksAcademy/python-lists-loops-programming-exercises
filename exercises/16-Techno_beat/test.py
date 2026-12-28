import os
import runpy

import pytest

APP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "app.py")


def run():
    """Execute app.py from scratch and return its variables."""
    return runpy.run_path(APP)


@pytest.mark.it("The function lyrics_generator should exist")
def test_function_exists():
    assert callable(run().get("lyrics_generator"))


@pytest.mark.it("The function should return the lyrics for each list of beats")
@pytest.mark.parametrize("beats, lyrics", [
    ([0, 0, 1, 1, 0, 0, 0], "Boom Boom Drop the bass Drop the bass Boom Boom Boom"),
    ([1, 1, 1, 0], "Drop the bass Drop the bass Drop the bass !!!Break the bass!!! Boom"),
    ([1, 1, 0, 1], "Drop the bass Drop the bass Boom Drop the bass"),
    ([0, 0, 0], "Boom Boom Boom"),
])
def test_returned_lyrics(beats, lyrics):
    # Extra spaces are not compared
    assert run()["lyrics_generator"](beats).split() == lyrics.split()

from solutions.types import LoadTextCallable

from .part_2 import solve


def test_part_2(load_text: LoadTextCallable):
    lines = load_text("input")
    assert solve(lines) == (11719, 14667)

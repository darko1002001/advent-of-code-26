from solutions.types import LoadTextCallable

from .part_2 import solve


def test_part_2_sample(load_text: LoadTextCallable):
    lines = load_text("input_test")
    known_coordinates = {"1": (11, 20), "2": (10, 22), "3": (12, 20)}
    assert solve(lines, known_coordinates, "7") == (12, 22)


def test_part_2(load_text: LoadTextCallable):
    lines = load_text("input")
    known_coordinates = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}
    assert solve(lines, known_coordinates, "2026") == (45, 57)

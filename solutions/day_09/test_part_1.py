from solutions.types import LoadTextCallable

from .part_1 import calculate, solve


def test_part_1_sample1(load_text: LoadTextCallable):
    lines = load_text("input_test1")
    assert solve(lines) == 290521


def test_part_1_sample2(load_text: LoadTextCallable):
    lines = load_text("input_test2")
    assert solve(lines) == 50104


def test_part_1_sample3(load_text: LoadTextCallable):
    lines = load_text("input_test3")
    assert solve(lines) == 1853455


def test_calculate(load_text: LoadTextCallable):
    lines = load_text("input_test4")
    assert calculate(lines) == 1853455


def test_part_1(load_text: LoadTextCallable):
    lines = load_text("input")
    assert solve(lines) == 8086139415

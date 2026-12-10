from solutions.types import LoadSectionsCallable

from .part_2 import solve


def test_part_2_sample(load_sections: LoadSectionsCallable):
    sections = load_sections("input_test")
    assert solve(sections) == 21 * 16 * 34


def test_part_j(load_sections: LoadSectionsCallable):
    sections = load_sections("input")
    assert solve(sections) == 928742400

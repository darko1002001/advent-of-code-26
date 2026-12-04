import logging

from solutions.types import Section

logger = logging.getLogger(__name__)

codes = "roygbv"
unknown_code = "?"


def solve(inputs: Section) -> int:
    return sum([resolve(instruction) for instruction in inputs])


def resolve(item: str) -> int:
    chars = list(item)
    n = len(item)
    return min_sequence(chars, n)


def min_sequence(item: list[str], n: int) -> int:
    for i in range(1, n + 1):
        prefix: list[str] = item[:i]
        for test_prefix in generate_prefixes(prefix, 0, i):
            if compare_equal(test_prefix, item):
                return i

    return 0


def generate_prefixes(prefix: list[str], current_index: int, total: int):
    if current_index == total:
        yield prefix
    elif prefix[current_index] != unknown_code:
        yield from generate_prefixes(prefix, current_index + 1, total)
    else:
        for ch in codes:
            prefix[current_index] = ch
            yield from generate_prefixes(prefix, current_index + 1, total)
            prefix[current_index] = "?"


def compare_equal(prefix: list[str], target: list[str] | str) -> bool:
    n = len(prefix)
    for i, ch in enumerate(target):
        if ch == "?":
            continue
        if ch != prefix[i % n]:
            return False
    return True

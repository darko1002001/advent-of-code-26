import logging
import sys

from solutions.types import Section

logger = logging.getLogger(__name__)

codes = "roygbv"
unknown_code = "?"


def solve(inputs: Section) -> int:
    instruction = "".join(inputs)
    return resolve(instruction)


def resolve(item: str) -> int:
    n = len(item)
    sys.setrecursionlimit(n + 100)
    chars = list(item)
    n = len(item)
    return min_sequence(chars, n)


def min_sequence(item: list[str], n: int) -> int:
    for i in range(1, n + 1):
        prefix: list[str] = item[:i]
        for test_prefix in generate_prefixes(prefix, item, 0, i):
            if compare_equal(test_prefix, item):
                return i

    return 0


def generate_prefixes(
    prefix: list[str], target: list[str], current_index: int, total: int
):
    if current_index == total:
        yield prefix.copy()
    elif prefix[current_index] != unknown_code:
        yield from generate_prefixes(prefix, target, current_index + 1, total)
    else:
        possible_codes = find_possible_codes(current_index, len(prefix), target)
        for ch in possible_codes:
            prefix[current_index] = ch
            yield from generate_prefixes(prefix, target, current_index + 1, total)
            prefix[current_index] = "?"


def find_possible_codes(index: int, jump: int, target: list[str]) -> list[str]:
    items = set(target[index + jump :: jump]) - {unknown_code}
    if len(items) > 1:
        return []  #  do not go forward the prefix is not possible
    return list(items) or [codes[0]]


def compare_equal(prefix: list[str], target: list[str] | str) -> bool:
    n = len(prefix)
    for i, ch in enumerate(target):
        if ch == "?":
            continue
        if ch != prefix[i % n]:
            return False
    return True

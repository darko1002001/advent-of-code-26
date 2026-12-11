import logging
import math
import re

from solutions.types import Section

logger = logging.getLogger(__name__)

INPUT_KEY = 2026
VARIABLE_NAME = "acc"

REGEX = re.compile(
    r"acc = (-?\d+|acc)(?:\s{1})(.{1})(?:\s{1})?(-?\d+|acc)?(?:(?:\s{1}if acc )?(.?)(?: )?(-?\d+))?"
)

Range = tuple[int, int]


def solve(inputs: Section) -> int:
    ranges: list[Range] = [(INPUT_KEY, INPUT_KEY)]
    for row in reversed(inputs):
        l1, s1, r1, s2, r2 = REGEX.findall(row)[0]
        next_ranges: list[Range] = []
        for lo, hi in ranges:
            fired = invert(lo, hi, l1, s1, r1)
            if not s2:
                next_ranges.append(fired)
                continue
            next_ranges += clip(*fired, s2, int(r2), True)
            next_ranges += clip(lo, hi, s2, int(r2), False)
        ranges = merge(next_ranges)

    return sum(hi - lo + 1 for lo, hi in ranges)


def invert(lo: int, hi: int, l1: str, s1: str, r1: str) -> Range:
    if l1 == VARIABLE_NAME:  # acc = acc +/- X
        delta = int(r1) if s1 == "+" else -int(r1)
        return lo - delta, hi - delta
    x = int(l1)
    if s1 == "-":  # acc = X - acc, reflection flips endpoints
        return x - hi, x - lo
    return lo - x, hi - x  # acc = X + acc


def clip(lo: int, hi: int, sign: str, right: int, condition: bool) -> list[Range]:
    if sign == "<":
        bounds = (-math.inf, right - 1) if condition else (right, math.inf)
    else:
        bounds = (right + 1, math.inf) if condition else (-math.inf, right)
    lo, hi = max(lo, bounds[0]), min(hi, bounds[1])
    return [(lo, hi)] if lo <= hi else []


def merge(ranges: list[Range]) -> list[Range]:
    merged: list[Range] = []
    for lo, hi in sorted(ranges):
        if merged and lo <= merged[-1][1] + 1:
            merged[-1] = (merged[-1][0], max(merged[-1][1], hi))
        else:
            merged.append((lo, hi))
    return merged

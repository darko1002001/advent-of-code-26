import logging
import re

from solutions.types import Section

logger = logging.getLogger(__name__)

INPUT_KEY = 2026
VARIABLE_NAME = "acc"

REGEX = re.compile(
    r"acc = (-?\d+|acc)(?:\s{1})(.{1})(?:\s{1})?(-?\d+|acc)?(?:(?:\s{1}if acc )?(.?)(?: )?(-?\d+))?"
)


def solve(inputs: Section) -> int:
    acc = INPUT_KEY
    for row in inputs:
        matches = REGEX.findall(row)[0]
        s1, s2 = map(str, [matches[1], matches[3]])
        mapped_matches = [matches[0], matches[2], matches[4]]
        l1, r1, r2 = [
            acc if value == VARIABLE_NAME else value for value in mapped_matches
        ]
        if should_pass(acc, s2, r2):
            if s1 == "+":
                acc = int(l1) + int(r1)
            else:
                acc = int(l1) - int(r1)

    return acc


def should_pass(left: int | str, sign: str, right: int | str) -> bool:
    if not sign:
        return True
    if sign == "<":
        return int(left) < int(right)
    return int(left) > int(right)

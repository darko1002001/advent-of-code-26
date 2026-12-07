import logging
import re
from collections import deque

from solutions.types import Coordinate, Section

type At = tuple[int, int]
type Between = tuple[str, str]
type From = tuple[int, int, str]
type AtSet = dict[str, At]
type FromSet = dict[str, From]
type BetweenSet = dict[str, Between]
logger = logging.getLogger(__name__)

IS_AT_REGEX = re.compile(r"^(\w+) is at (\d+),(\d+)$", re.MULTILINE)
IS_BETWEEN_REGEX = re.compile(r"^(\w+) is between (\w+) and (\w+)$", re.MULTILINE)
IS_AT_FROM_REGEX = re.compile(r"^(\w+) is (.\w+),(.\d+) from (\w+)$", re.MULTILINE)


def solve(inputs: Section) -> Coordinate:
    at_set = {
        key: (int(x), int(y)) for key, x, y in IS_AT_REGEX.findall("\n".join(inputs))
    }
    from_set = {
        key: (int(x), int(y), value)
        for key, x, y, value in IS_AT_FROM_REGEX.findall("\n".join(inputs))
    }
    between_set = {
        key: (a, b) for key, a, b in IS_BETWEEN_REGEX.findall("\n".join(inputs))
    }
    trace(at_set, between_set, from_set)

    return at_set["SHOVEL"]


def trace(at_set: AtSet, between_set: BetweenSet, from_set: FromSet):
    q = deque(["SHOVEL"])
    while q:
        to_resolve = q.pop()
        if to_resolve in at_set:
            continue
        if to_resolve in between_set:
            a, b = between_set[to_resolve]
            if a in at_set and b in at_set:
                x1, y1 = at_set[a]
                x2, y2 = at_set[b]
                at_set[to_resolve] = ((x1 + x2) // 2, (y1 + y2) // 2)
            else:
                q.extendleft([a, b, to_resolve])
        if to_resolve in from_set:
            dx, dy, target = from_set[to_resolve]
            if target in at_set:
                x, y = at_set[target]
                at_set[to_resolve] = (x + dx, y + dy)
            else:
                q.extendleft([target, to_resolve])

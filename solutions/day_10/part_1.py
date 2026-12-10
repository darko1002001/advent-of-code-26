import logging
import math
from collections import deque

from solutions import utils
from solutions.types import Coordinate, Section

logger = logging.getLogger(__name__)


def solve(sections: list[Section]) -> int:
    return math.prod([solve_section(section) for section in sections])


def solve_section(section: Section) -> int:
    starts = find_starts(section)
    q = deque(starts)
    ends = find_ends(section)
    distances: dict[Coordinate, int] = {start: 0 for start in starts}
    while q:
        item = q.popleft()
        i, j = item
        for di, dj in utils.DIRECTIONS:
            nitem = di + i, dj + j
            ni, nj = nitem
            if (
                utils.in_grid_bounds(section, nitem)
                and nitem not in distances
                and section[ni][nj] != "#"
            ):
                distances[nitem] = distances[item] + 1
                q.append(nitem)

    return sum([distances[end] for end in ends])


def find_starts(section: Section) -> list[Coordinate]:
    return find_all(section, "@")


def find_ends(section: Section) -> list[Coordinate]:
    return find_all(section, "S")


def find_all(section: Section, item: str) -> list[Coordinate]:
    return [(i, j) for i, j, value in utils.traverse_grid(section) if value == item]

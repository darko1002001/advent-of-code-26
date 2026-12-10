import heapq as hq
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
    ends = find_ends(section)
    q = deque(ends)
    distances: dict[Coordinate, int] = {end: 0 for end in ends}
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

    items = tuple(starts)
    steps: dict[tuple[Coordinate, ...], int] = {items: 0}
    heap = [(max(distances.get(item, math.inf) for item in items), 0, items)]
    while heap:
        bound, step, items = hq.heappop(heap)
        if bound == step:
            return step

        for di, dj in utils.DIRECTIONS:
            nitems = tuple(move(section, item, di, dj) for item in items)
            nbound = max(distances.get(nitem, math.inf) for nitem in nitems)
            if nbound != math.inf and step + 1 < steps.get(nitems, math.inf):
                steps[nitems] = step + 1
                hq.heappush(heap, (step + 1 + nbound, step + 1, nitems))

    raise ValueError("NO solution found...")


def move(section: Section, item: Coordinate, di: int, dj: int) -> Coordinate:
    i, j = item
    nitem = di + i, dj + j
    ni, nj = nitem
    if utils.in_grid_bounds(section, nitem) and section[ni][nj] != "#":
        return nitem
    return item


def find_starts(section: Section) -> list[Coordinate]:
    return find_all(section, "@")


def find_ends(section: Section) -> list[Coordinate]:
    return find_all(section, "S")


def find_all(section: Section, item: str) -> list[Coordinate]:
    return [(i, j) for i, j, value in utils.traverse_grid(section) if value == item]

import logging
from collections import defaultdict, deque
from typing import Callable

from solutions.types import Coordinate, Graph, Section

logger = logging.getLogger(__name__)


# All 8 rotations/mirrors of a square grid.
SYMMETRIES: list[Callable[[int, int], Coordinate]] = [
    lambda x, y: (x, y),
    lambda x, y: (-x, y),
    lambda x, y: (x, -y),
    lambda x, y: (-x, -y),
    lambda x, y: (y, x),
    lambda x, y: (-y, x),
    lambda x, y: (y, -x),
    lambda x, y: (-y, -x),
]


def solve(
    inputs: Section, known_coordinates: dict[str, Coordinate], wanted_id: str
) -> Coordinate:
    graph = build_graph(inputs)
    local = local_coordinates(graph)
    logger.debug(f"local {wanted_id=}: {local[wanted_id]}")

    for transform in SYMMETRIES:
        offsets = set()
        for key, (gx, gy) in known_coordinates.items():
            lx, ly = transform(*local[key])
            offsets.add((gx - lx, gy - ly))

        if len(offsets) == 1:
            ox, oy = offsets.pop()
            tx, ty = transform(*local[wanted_id])
            result = (tx + ox, ty + oy)
            logger.debug(f"{result=}")
            return result

    raise ValueError("no rotation/mirror fits the known coordinates")


def local_coordinates(graph: Graph) -> dict[str, Coordinate]:
    # Corners have 2 neighbors
    corners = [n for n, neighbors in graph.items() if len(neighbors) == 2]
    if len(corners) != 4:
        raise ValueError(f"expected 4 corners, got {len(corners)}: {corners}")

    origin = corners[0]
    distances_origin = bfs(graph, origin)

    # is closest to origin, can be 2 points in a square grid
    side_corner = min(corners[1:], key=lambda c: distances_origin[c])

    # A is the width or height of the grid
    a = distances_origin[side_corner]
    distances_side = bfs(graph, side_corner)

    coordinates = {}
    for node in graph:
        do = distances_origin[node]  # = x + y
        ds = distances_side[node]  # = (a - x) + y

        x = (do - ds + a) // 2
        y = (do + ds - a) // 2

        coordinates[node] = (x, y)

    return coordinates


def bfs(graph: Graph, start: str) -> dict[str, int]:
    dist = {start: 0}
    q = deque([start])
    while q:
        u = q.popleft()
        for v in graph[u]:
            if v not in dist:
                dist[v] = dist[u] + 1
                q.append(v)
    return dist


def build_graph(inputs: Section) -> dict[str, set[str]]:
    graph = defaultdict(set)
    for row in inputs:
        node, connectioon_str = row.split("-")
        connections = connectioon_str.split(",")
        graph[node] = graph[node].union(connections)
        for conn in connections:
            graph[conn].add(node)
    return graph

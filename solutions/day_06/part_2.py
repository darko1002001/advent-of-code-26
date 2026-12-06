import logging
from collections import defaultdict, deque

from solutions import utils
from solutions.types import Coordinate, Section

logger = logging.getLogger(__name__)


def solve(
    inputs: Section, known_coordinates: dict[str, tuple[int, int]], wanted_id: str
) -> tuple[int, int]:
    graph = build_graph(inputs)
    distances = {
        key: bfs(graph, key, coordinate)[wanted_id]
        for key, coordinate in known_coordinates.items()
    }
    logger.debug(f"{distances=}")

    return locate(known_coordinates, distances)


def locate(
    known_coordinates: dict[str, tuple[int, int]], distances: dict[str, int]
) -> tuple[int, int]:
    reference_key = next(iter(known_coordinates))[0]

    reference_x, reference_y = known_coordinates[reference_key]
    reference_distance = distances[reference_key]

    min_x, max_x = reference_x - reference_distance, reference_x + reference_distance
    min_y, max_y = reference_y - reference_distance, reference_y + reference_distance

    matches = []
    for x in range(min_x, max_x + 1):
        for y in range(min_y, max_y + 1):
            candidate = (x, y)
            if all(
                distances[key] == utils.manhattan_distance(candidate, point)
                for key, point in known_coordinates.items()
            ):
                matches.append(candidate)

    logger.debug(matches)
    return matches[0]


def bfs(graph: dict[str, set[str]], key: str, coordinate: Coordinate):
    dist = {}
    dist[key] = 0
    q = deque([key])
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

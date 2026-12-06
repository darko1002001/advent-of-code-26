import copy
import logging
from collections import defaultdict

from solutions.types import Section

logger = logging.getLogger(__name__)


def solve(inputs: Section) -> int:
    graph = build_graph(inputs)
    while len(graph) > 1:
        for key, values in copy.deepcopy(graph).items():
            if len(values) < 4:
                del graph[key]
                for value in values:
                    if value in graph:
                        graph[value].remove(key)

    return int(next(iter(graph.keys()), 0))


def build_graph(inputs: Section) -> dict[str, set[str]]:
    graph = defaultdict(set)
    for row in inputs:
        node, connectioon_str = row.split("-")
        connections = connectioon_str.split(",")
        graph[node] = graph[node].union(connections)
        for conn in connections:
            graph[conn].add(node)
    return graph

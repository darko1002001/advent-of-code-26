import logging

from solutions.types import Section

logger = logging.getLogger(__name__)

path_pattern = "roygbv"
long_pattern = path_pattern + path_pattern


def solve(inputs: Section) -> int:
    instruction = inputs[0]
    current_char = "r"
    total_distance = 0
    for next_char in instruction:
        total_distance += calculate_distance(current_char, next_char)
        current_char = next_char
    return total_distance


def calculate_distance(start: str, end: str) -> int:
    start_index = path_pattern.find(start)
    end_index = long_pattern.find(end, start_index + 1)
    return end_index - start_index

import logging
from collections import defaultdict

from solutions.types import Coordinate, Section

logger = logging.getLogger(__name__)


def solve(inputs: Section) -> int:
    square_count = 0
    mapping: dict[Coordinate, bool] = defaultdict(bool)
    for r_index, row in enumerate(inputs):
        for c_index, ch in enumerate(row):
            if ch == "#":
                mapping[(r_index, c_index)] = True

    for r_index, row in enumerate(inputs):
        for c_index, ch in enumerate(row):
            if ch == "#":
                square_count += find_squares(inputs, mapping, r_index, c_index)

    return square_count


def find_squares(
    inputs: Section,
    mapping: dict[Coordinate, bool],
    top_row_index: int,
    left_col_index: int,
) -> int:
    row_size = len(inputs)
    col_size = len(inputs[0])
    count = 0
    for right_col_index in range(left_col_index + 1, col_size):
        bot_row_index = top_row_index + right_col_index - left_col_index
        if (
            mapping[(top_row_index, right_col_index)]
            and mapping[(bot_row_index, left_col_index)]
            and mapping[(bot_row_index, right_col_index)]
        ):
            count += 1
    return count

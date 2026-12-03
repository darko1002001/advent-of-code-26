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
    top_left_row_index: int,
    top_left_col_index: int,
) -> int:
    row_size = len(inputs)
    col_size = len(inputs[0])
    count = 0
    for top_right_col_index in range(top_left_col_index + 1, col_size):
        for top_right_row_index in range(top_left_row_index, row_size):
            if mapping[(top_right_row_index, top_right_col_index)] == False:
                continue
            row_diff = top_right_row_index - top_left_row_index
            col_diff = top_right_col_index - top_left_col_index

            bottom_right_row_index, bottom_right_col_index = (
                top_right_row_index + col_diff,
                top_right_col_index - row_diff,
            )
            if mapping[(bottom_right_row_index, bottom_right_col_index)] == False:
                continue
            bottom_left_row_index, bottom_left_col_index = (
                bottom_right_row_index - row_diff,
                bottom_right_col_index - col_diff,
            )
            if mapping[(bottom_left_row_index, bottom_left_col_index)]:
                count += 1
    return count

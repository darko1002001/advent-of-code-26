import logging
from collections import defaultdict

from solutions import utils
from solutions.types import Coordinate, Grid

logger = logging.getLogger(__name__)


def solve(inputs: Grid) -> int:
    square_count = 0
    mapping: dict[Coordinate, bool] = {}
    for r_index, c_index, ch in utils.traverse_grid(inputs):
        if ch == "#":
            mapping[(r_index, c_index)] = True

    for r_index, c_index in mapping:
        square_count += find_squares(inputs, mapping, r_index, c_index)

    return square_count


def find_squares(
    inputs: Grid,
    mapping: dict[Coordinate, bool],
    top_left_row_index: int,
    top_left_col_index: int,
) -> int:
    row_size = len(inputs)
    col_size = len(inputs[0])
    count = 0
    for top_right_col_index in range(top_left_col_index + 1, col_size):
        for top_right_row_index in range(top_left_row_index, row_size):
            if (top_right_row_index, top_right_col_index) not in mapping:
                continue
            row_diff = top_right_row_index - top_left_row_index
            col_diff = top_right_col_index - top_left_col_index

            bottom_right_row_index, bottom_right_col_index = (
                top_right_row_index + col_diff,
                top_right_col_index - row_diff,
            )
            if (bottom_right_row_index, bottom_right_col_index) not in mapping:
                continue
            bottom_left_row_index, bottom_left_col_index = (
                bottom_right_row_index - row_diff,
                bottom_right_col_index - col_diff,
            )
            if (bottom_left_row_index, bottom_left_col_index) in mapping:
                count += 1
    return count

import logging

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
    top_row_index: int,
    left_col_index: int,
) -> int:
    col_size = len(inputs[0])
    count = 0
    for right_col_index in range(left_col_index + 1, col_size):
        bot_row_index = top_row_index + right_col_index - left_col_index
        if (
            (top_row_index, right_col_index) in mapping
            and (bot_row_index, left_col_index) in mapping
            and (bot_row_index, right_col_index) in mapping
        ):
            count += 1
    return count

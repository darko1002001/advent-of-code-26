import logging

from solutions import utils
from solutions.types import Coordinate, Grid, ModifiableGrid

logger = logging.getLogger(__name__)


def solve(grid: Grid) -> int:
    modifiable_grid = utils.to_modifiable_grid(grid)
    bfs(modifiable_grid)
    return calculate(modifiable_grid)


def bfs(grid: ModifiableGrid):
    changed = True
    while changed:
        changed = False
        for i, j, value in list(utils.traverse_grid(grid)):
            if value == "." and resolve(grid, (i, j)):
                changed = True


TILES = {"#", ".", "|", "-", "F", "7", "L", "J"}

TILE_CONNECTS = {
    "|": {"N", "S"},
    "-": {"W", "E"},
    "F": {"S", "E"},
    "7": {"S", "W"},
    "L": {"N", "E"},
    "J": {"N", "W"},
}


def blocked_to(grid: Grid, coordinate: Coordinate, direction: str) -> bool:
    if not in_grid(grid, coordinate):
        return True
    i, j = coordinate
    if grid[i][j] == "#":
        return True
    return grid[i][j] in {
        key for key, values in TILE_CONNECTS.items() if direction not in values
    }


def open_to(grid: Grid, coordinate: Coordinate, direction: str) -> bool:
    if not in_grid(grid, coordinate):
        return False
    i, j = coordinate
    if grid[i][j] == "#":
        return False
    return grid[i][j] in {
        key for key, values in TILE_CONNECTS.items() if direction in values
    }


def resolve(grid: ModifiableGrid, coordinate: Coordinate):
    i, j = coordinate
    item = grid[i][j]
    if item != ".":
        return False
    north = i - 1, j
    south = i + 1, j
    west = i, j - 1
    east = i, j + 1

    blocked_north = blocked_to(grid, north, "S")
    blocked_east = blocked_to(grid, east, "W")
    blocked_west = blocked_to(grid, west, "E")
    blocked_south = blocked_to(grid, south, "N")

    open_north = open_to(grid, north, "S")
    open_east = open_to(grid, east, "W")
    open_west = open_to(grid, west, "E")
    open_south = open_to(grid, south, "N")

    blocked = {
        "N": blocked_north,
        "S": blocked_south,
        "E": blocked_east,
        "W": blocked_west,
    }
    opened = {"N": open_north, "S": open_south, "E": open_east, "W": open_west}

    candidates = [
        tile
        for tile, dirs in TILE_CONNECTS.items()
        if not any(blocked[d] for d in dirs)
        and not any(opened[d] for d in {"N", "S", "E", "W"} - dirs)
    ]
    new_value: str | None = candidates[0] if len(candidates) == 1 else None

    if new_value:
        grid[i][j] = new_value
        return True
    return False


def in_grid(grid: Grid, coordinate: Coordinate) -> bool:
    m = len(grid)
    n = len(grid[0])
    i, j = coordinate
    return 0 <= i < m and 0 <= j < n


microseconds_map = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}


def calculate(grid: Grid) -> int:
    return sum(
        [
            microseconds_map.get(value, 0) * (1 + i + 1000 * j)
            for i, j, value in utils.traverse_grid(grid)
        ]
    )

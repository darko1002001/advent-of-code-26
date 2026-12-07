import logging
import re

import z3

from solutions.types import Coordinate, Section

logger = logging.getLogger(__name__)

IS_AT_REGEX = re.compile(r"(\w+) is at (-?\d+),(-?\d+)")
IS_AT_FROM_REGEX = re.compile(r"(\w+) is ([+-]\d+),([+-]\d+) from (\w+)")
IS_BETWEEN_REGEX = re.compile(r"(\w+) is between (\w+) and (\w+)")

KEY_TO_FIND = "X"


def solve(inputs: Section, key: str = KEY_TO_FIND) -> Coordinate:
    coordinates: dict[str, tuple[z3.ArithRef, z3.ArithRef]] = {}

    def p(name: str) -> tuple[z3.ArithRef, z3.ArithRef]:
        if name not in coordinates:
            coordinates[name] = (z3.Real(f"{name}_x"), z3.Real(f"{name}_y"))
        return coordinates[name]

    solver = z3.Solver()
    for line in inputs:
        line = line.strip()
        if m := IS_AT_REGEX.fullmatch(line):
            x, y = p(m[1])
            solver.add(x == int(m[2]), y == int(m[3]))
        elif m := IS_AT_FROM_REGEX.fullmatch(line):
            (x, y), (bx, by) = p(m[1]), p(m[4])
            solver.add(x == bx + int(m[2]), y == by + int(m[3]))
        elif m := IS_BETWEEN_REGEX.fullmatch(line):
            (x, y), (ax, ay), (bx, by) = p(m[1]), p(m[2]), p(m[3])
            solver.add(2 * x == ax + bx, 2 * y == ay + by)
        else:
            raise ValueError(f"Unparseable line: {line!r}")

    if solver.check() != z3.sat:
        raise ValueError("Instructions are inconsistent")

    model = solver.model()

    tx, ty = p(key)
    sol_x, sol_y = model.eval(tx), model.eval(ty)

    assert isinstance(sol_x, z3.RatNumRef) and isinstance(sol_y, z3.RatNumRef)

    fx, fy = sol_x.as_long(), sol_y.as_long()
    return int(fx), int(fy)

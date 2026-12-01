import logging
import math
from collections import defaultdict

from solutions.types import Section

logger = logging.getLogger(__name__)


def solve(inputs: Section) -> int:
    numbers_list: list[int] = [int(val) for val in inputs]
    counter_map: defaultdict[int, int] = defaultdict(int)
    for number in numbers_list:
        counter_map[number] = counter_map[number] + 1
    values = sorted(counter_map.items(), key=lambda x: -x[1])[:3]
    return math.prod([val for val, _ in values])

import logging
import math
from collections import defaultdict

from solutions.types import Section

logger = logging.getLogger(__name__)


def solve(inputs: Section) -> int:
    ids = defaultdict(int)
    for _in in inputs:
        ids[_in] = ids[_in] + 1
    values = sorted(ids.items(), key=lambda x: -x[1])
    results = [int(val[0]) for val in values[:3]]
    return math.prod(results)

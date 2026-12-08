import logging
from math import isqrt

from solutions.types import Section

logger = logging.getLogger(__name__)

PASS_START_TO_ADD = 100000000000000


def source_char(seed: str, p: int) -> str:
    """Map 0-indexed position p back to a seed char."""
    l0 = len(seed)
    while p >= l0:
        q = p - l0
        n = (1 + isqrt(1 + 8 * q)) // 2  # largest n with n(n-1)/2 <= q
        k = q - n * (n - 1) // 2  # offset inside block n
        p = 2 * n - 2 - k  # reversed copy of s[n-1 : 2n-1]
    return seed[p]


def solve(inputs: Section) -> str:
    seed = inputs[0].split(": ")[1]
    pass_start = int(inputs[1].split(": ")[1]) + PASS_START_TO_ADD
    pass_length = int(inputs[2].split(": ")[1])
    start = pass_start - 1  # 1-indexed -> 0-indexed
    return "".join(source_char(seed, start + i) for i in range(pass_length))

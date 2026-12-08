import logging

from solutions.types import Section

logger = logging.getLogger(__name__)


def solve(inputs: Section) -> str:
    password = inputs[0].split(": ")[1]
    pass_start = int(inputs[1].split(": ")[1])
    pass_length = int(inputs[2].split(": ")[1])
    i = 0
    while len(password) <= pass_start + pass_length:
        to_add = password[i : 2 * i + 1][::-1]
        password = password + to_add
        i += 1
    return password[pass_start - 1 : pass_start + pass_length - 1]

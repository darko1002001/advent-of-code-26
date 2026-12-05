import logging
from itertools import product

from solutions.types import Section

logger = logging.getLogger(__name__)


def solve(inputs: Section, max_presses: int = 3) -> int:
    commands = inputs[0].split(" ")
    commands = [cmd[1:-1] for cmd in commands]
    all_commands = [list(i) for i in product(commands, repeat=max_presses)]
    numbers = {run_commands(command_set) for command_set in all_commands}
    return sum(numbers)


def run_commands(commands: list[str]) -> int:
    value = "0"
    for command in commands:
        if command == "bksp":
            if len(value) == 1:
                value = "0"
            else:
                value = value[:-1]
        elif command == "oct":
            value = str(oct(int(value))[2:])
        elif "->" in command:
            l, r = command.split("->")
            value = value.replace(l, r)
        elif "*" in command:
            multiplier = int(command[1:])
            value = str(int(value) * multiplier)
        elif "/" in command:
            divisor = int(command[1:])
            value = str(int(value) // divisor)
        else:
            if value == "0":
                value = command
            else:
                value = value + command

    return int(value)

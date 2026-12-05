import logging

from solutions.types import Section

logger = logging.getLogger(__name__)

MAX_VALUE = 9999


def solve(inputs: Section) -> int:
    possible_commands = inputs[0].split(" ")
    possible_commands = [cmd[1:-1] for cmd in possible_commands]
    numbers = {0}
    total_sum = 0
    while True:
        all_numbers: set[int] = set()
        for number in numbers:
            for cmd in possible_commands:
                all_numbers.add(run_command(cmd, number))
        numbers = all_numbers
        current_sum = sum(numbers)
        if current_sum == total_sum:
            break
        total_sum = current_sum

    return total_sum


def run_command(command: str, value: int) -> int:
    if command == "bksp":
        if value < 10:
            value = 0
        else:
            value = value % 10
    elif command == "oct":
        new_value = int(oct(value)[2:])
        if new_value <= MAX_VALUE:
            value = new_value
    elif "->" in command:
        l, r = command.split("->")
        value = int(str(value).replace(l, r))
    elif "*" in command:
        multiplier = int(command[1:])
        new_value = int(value) * multiplier
        if new_value <= MAX_VALUE:
            value = new_value
    elif "/" in command:
        divisor = int(command[1:])
        value = value // divisor
    else:
        to_append = int(command)
        if value == 0:
            value = to_append
        else:
            new_value = value * 10 + to_append
            if new_value <= MAX_VALUE:
                value = new_value

    return int(value)

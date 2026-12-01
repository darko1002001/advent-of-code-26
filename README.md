# advent-of-code-26
Advent of code challenges 2026


## Setup

```uv sync```


## Using copier to create a new day

Run the command

```uv run copier copy template solutions```

and answer the prompt for the day number (e.g. `02`). This creates
`solutions/day_XX/` with `part_1.py`, `part_2.py`, their tests, and empty
`input.txt` / `input_test.txt`.


## Running the tests

Run all part 1 tests for a day:

```uv run pytest solutions/day_01/test_part_1.py```

Run a single part 1 test function:

```uv run pytest solutions/day_01/test_part_1.py::test_part_1_sample```

```uv run pytest solutions/day_01/test_part_1.py::test_part_1```

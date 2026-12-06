from typing import Callable

type Grid = list[str] | list[list[str]]
type ModifiableGrid = list[list[str]]
type Coordinate = tuple[int, int]

type Graph = dict[str, set[str]]

type Section = list[str]
type LoadTextCallable = Callable[[str], Section]
type LoadSectionsCallable = Callable[[str], list[Section]]

from dataclasses import dataclass
from typing import TypeAlias

Matrix2D: TypeAlias = list[list[int]]


@dataclass
class Coord2D:
    x: int
    y: int


def gen_grid(w: int, h: int) -> Matrix2D:
    return [[0 for x in range(w)] for y in range(h)]


def print_grid(matrix: Matrix2D) -> None:
    for row in matrix:
        print(" ".join(map(str, row)))

from src.grid import Grid
from src.utils import Coord2D
import math


# Euclidian distance
def calc_heuristic(start: Coord2D, end: Coord2D) -> float:
    return math.sqrt((start.x - end.x) ** 2 + (start.y - end.y) ** 2)


def get_neighbours(pos: Coord2D, matrix_size: Coord2D) -> list[Coord2D]:
    neighbours: list[Coord2D] = []

    for dx in range(-1, 2):
        for dy in range(-1, 2):

            if dx == 0 and dy == 0:
                continue

            new_x = pos.x + dx
            new_y = pos.y + dy

            if 0 <= new_x < matrix_size.x and 0 <= new_y < matrix_size.y:
                neighbours.append(Coord2D(new_x, new_y))

    return neighbours

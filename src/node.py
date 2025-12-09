from src import colors
from src.utils import Coord2D


class Node:
    def __init__(self, pos: Coord2D, size: float) -> None:
        self.pos = pos
        self.x = pos.x * size
        self.y = pos.y * size
        self.color = colors.WHITE
        self.neighbours = []
        self.g = float("inf")
        self.f = float("inf")
        self.size = size

    def __repr__(self) -> str:
        return f"N({self.x},{self.y})"

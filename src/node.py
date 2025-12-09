from src import colors
from src.utils import Coord2D
from enum import Enum


class NodeType(Enum):
    NORMAL = 1
    WALL = 2
    CLOSED = 3
    OPENED = 4


class Node:
    def __init__(
        self, pos: Coord2D, size: float, type: NodeType = NodeType.NORMAL
    ) -> None:
        self.pos = pos
        self.x = pos.x * size
        self.y = pos.y * size
        self.color = colors.WHITE
        self.neighbours = []
        self.g = float("inf")
        self.f = float("inf")
        self.size = size
        self.type = type

    def __repr__(self) -> str:
        match self.type:
            case NodeType.NORMAL:
                return "[ ]"

            case NodeType.WALL:
                return "W"

            case _:
                return ""

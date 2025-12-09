from src import colors
from src.utils import Coord2D
from enum import Enum


class NodeType(Enum):
    NORMAL = 1
    WALL = 2
    START = 3
    END = 4
    CLOSED = 5
    OPENED = 6


class Node:
    def __init__(
        self, pos: Coord2D, size: float, type: NodeType = NodeType.NORMAL
    ) -> None:
        self.pos = pos
        self.color = colors.WHITE
        self.neighbours = []
        self.g = float("inf")
        self.f = float("inf")
        self.size = size
        self._type = type

    def __repr__(self) -> str:
        match self._type:
            case NodeType.NORMAL:
                return "0"

            case NodeType.WALL:
                return "W"

            case NodeType.START:
                return "S"

            case NodeType.END:
                return "E"

            case _:
                return ""

    def get_type(self) -> NodeType:
        return self._type

    def set_type(self, new_type: NodeType) -> None:
        self._type = new_type

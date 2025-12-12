from pygame import Surface
import pygame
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
        self, pos: Coord2D, g: float, h: float, type: NodeType = NodeType.NORMAL
    ) -> None:
        self.pos = pos
        self.neighbours = []
        self.g = g
        self.h = h
        # self.size = size
        self._type = type

        self.parent: "Node" = None

    @property
    def f(self):
        return self.g * self.h

    @property
    def color(self):
        match self._type:
            case NodeType.NORMAL:
                return colors.WHITE

            case NodeType.WALL:
                return colors.BLACK

            case NodeType.START:
                return colors.RED

            case NodeType.END:
                return colors.YELLOW

            case _:
                return colors.MINT

    def __lt__(self, other: "Node") -> bool:
        return self.f < other.f

    def __eq__(self, other) -> bool:
        return self.pos == other.pos

    def __repr__(self) -> str:
        # return f"pos: {self.pos}, g: {self.g}, f: {self.f}, parent: {self.parent}"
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

    def draw(self, win: Surface, size: tuple[float, float]):
        pygame.draw.rect(win, self.color, (self.pos.x, self.pos.y, size[0], size[1]))

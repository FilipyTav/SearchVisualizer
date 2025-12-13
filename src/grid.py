from pygame import Surface
import src.colors
from src.node import Node, NodeType
from src.utils import Coord2D
from typing import TypeAlias
from src.node import Node

Matrix2D: TypeAlias = list[list[int]]
NodeMatrix2D: TypeAlias = list[list[Node]]


class Grid:
    def __init__(self, w: int, h: int) -> None:
        self.w = w
        self.h = h
        self.nodes: NodeMatrix2D = self.gen(w, h)
        self.start_pos: Coord2D = Coord2D(-1, -1)
        self.end_pos: Coord2D = Coord2D(-1, -1)

    def gen(self, w: int, h: int) -> NodeMatrix2D:
        return [[Node(Coord2D(x, y), 0, 0) for x in range(w)] for y in range(h)]

    def clear(self):
        self.start_pos = Coord2D(-1, -1)
        self.end_pos = Coord2D(-1, -1)
        self.nodes = [
            [Node(Coord2D(x, y), 0, 0) for x in range(self.w)] for y in range(self.h)
        ]

    def get(self, pos: Coord2D):
        return self.nodes[pos.y][pos.x]

    def set(self, pos: Coord2D, type: NodeType) -> None:
        if pos == self.start_pos:
            self.start_pos = Coord2D(-1, -1)

        if pos == self.end_pos:
            self.end_pos = Coord2D(-1, -1)

        match type:
            case NodeType.NORMAL:
                pass

            case NodeType.WALL:
                pass

            case NodeType.START:
                self.set(self.start_pos, NodeType.NORMAL)
                self.start_pos = pos

            case NodeType.END:
                self.set(self.end_pos, NodeType.NORMAL)
                self.end_pos = pos

            case NodeType.PATH:
                pass

            case _:
                pass

        self.nodes[pos.y][pos.x].set_type(type)

    def __str__(self) -> str:
        max_len = 0
        for row in self.nodes:
            for node in row:
                max_len = max(max_len, len(repr(node)))

        align_width = max_len + 2

        output_lines = []

        output_lines.append(
            f"--- Detailed Grid Print ({self.h} rows x {self.w} columns) ---"
        )

        for row in self.nodes:
            row_output = []
            for node in row:
                node_repr = repr(node)
                row_output.append(f"{node_repr:<{align_width}}")

            output_lines.append("| " + " ".join(row_output) + " |")

        return "\n".join(output_lines)

    def get_cell_size(self, win: Surface):
        win_width, win_height = win.get_size()  # Get the actual window size

        # Use integer division for the official cell width/height
        cell_width = win_width // self.w
        cell_height = win_height // self.h

        return (cell_width, cell_height)

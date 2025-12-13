import random
from collections import deque
from pygame import Surface
from src.node import Node, NodeType
from src.utils import Coord2D, get_neighbours_two_steps
from typing import Deque, TypeAlias
from src.node import Node

Matrix2D: TypeAlias = list[list[int]]
NodeMatrix2D: TypeAlias = list[list[Node]]


class Grid:
    def __init__(self, w: int, h: int) -> None:
        self.w = w
        self.h = h
        self.nodes: NodeMatrix2D = self.gen(w, h)
        self.start_pos = None
        self.end_pos = None

    def gen(self, w: int, h: int) -> NodeMatrix2D:
        return [[Node(Coord2D(x, y), 0, 0) for x in range(w)] for y in range(h)]

    def clear(self):
        self.start_pos = None
        self.end_pos = None
        self.nodes = [
            [Node(Coord2D(x, y), 0, 0) for x in range(self.w)] for y in range(self.h)
        ]

    def get(self, pos: Coord2D):
        pos_clamp: Coord2D = Coord2D(
            max(0, min(pos.x, self.w - 1)), max(0, min(pos.y, self.h - 1))
        )

        return self.nodes[pos_clamp.y][pos_clamp.x]

    def set(self, pos: Coord2D, type: NodeType) -> None:
        if pos == self.start_pos:
            self.start_pos = None

        if pos == self.end_pos:
            self.end_pos = None

        match type:
            case NodeType.NORMAL:
                pass

            case NodeType.WALL:
                # if node._type == NodeType.WALL:
                #     self.nodes[pos.y][pos.x].set_type(NodeType.NORMAL)
                pass

            case NodeType.START:
                if self.start_pos:
                    self.set(self.start_pos, NodeType.NORMAL)
                self.start_pos = pos

            case NodeType.END:
                if self.end_pos:
                    self.set(self.end_pos, NodeType.NORMAL)
                self.end_pos = pos

            case NodeType.PATH:
                pass

            case _:
                pass

        self.get(pos).set_type(type)

    def set_all(self, type: NodeType):
        for row in self.nodes:
            for node in row:
                self.set(node.pos, type)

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

    def get_random(self):
        x = random.randint(0, len(self.nodes) - 1)
        y = random.randint(0, len(self.nodes[0]) - 1)
        return self.get(Coord2D(x, y))

    def gen_random_walls(self):
        self.clear()
        # In percentage
        wall_probability: float = 30

        for row in self.nodes:
            for node in row:
                prob: float = random.random()
                if prob < (wall_probability / 100):
                    self.set(node.pos, NodeType.WALL)

    def gen_maze_dfs(self):
        self.set_all(NodeType.WALL)

        start: Node = self.get_random()
        end: Node = start
        while end == start:
            end = self.get_random()

        self.set(start.pos, NodeType.NORMAL)
        self.set(end.pos, NodeType.NORMAL)

        visited: set[Coord2D] = set()
        stack: Deque[Coord2D] = deque()

        current_pos: Coord2D = start.pos
        visited.add(current_pos)
        stack.append(current_pos)

        while stack:
            current_pos = stack.pop()

            neighbours: list[Coord2D] = get_neighbours_two_steps(
                current_pos, Coord2D(self.w, self.h)
            )
            unvisited_neighbours = [n for n in neighbours if n not in visited]

            if unvisited_neighbours:
                stack.append(current_pos)

                next_pos: Coord2D = random.choice(unvisited_neighbours)

                wall_pos = Coord2D(
                    (current_pos.x + next_pos.x) // 2, (current_pos.y + next_pos.y) // 2
                )

                self.set(wall_pos, NodeType.NORMAL)
                self.set(next_pos, NodeType.NORMAL)

                visited.add(next_pos)
                stack.append(next_pos)

        self.set(start.pos, NodeType.START)
        self.set(end.pos, NodeType.END)

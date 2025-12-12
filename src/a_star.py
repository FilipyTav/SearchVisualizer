from src.node import Node, NodeType
from src.grid import Grid, Matrix2D, NodeMatrix2D
from src.utils import Coord2D
import math
import heapq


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


def reconstruct_path(node: Node) -> list[Coord2D]:
    path = []
    current = node

    while current:
        path.append(current.pos)
        current = current.parent

    return path[::-1]


def search(matrix: Grid, start: Coord2D, end: Coord2D) -> list[Coord2D]:
    start_node: Node = Node(start, 0, calc_heuristic(start, end))

    open_list: list[Node] = [start_node]
    open_dict: dict[Coord2D, Node] = {start_node.pos: start_node}
    closed_set: set[Coord2D] = set()

    while open_list:
        best_node = heapq.heappop(open_list)

        if best_node.pos == end:
            return reconstruct_path(best_node)

        closed_set.add(best_node.pos)

        for n_pos in get_neighbours(
            best_node.pos, Coord2D(len(matrix.nodes), len(matrix.nodes[0]))
        ):
            if n_pos in closed_set or matrix.get(n_pos)._type == NodeType.WALL:
                continue

            new_g: float = best_node.g + calc_heuristic(best_node.pos, n_pos)

            neighbour = Node(
                n_pos,
                new_g,
                calc_heuristic(n_pos, end),
            )

            if neighbour not in open_list:
                neighbour.parent = best_node
                heapq.heappush(open_list, neighbour)
                open_dict[n_pos] = neighbour
            elif new_g < open_dict[n_pos].g:
                n = open_dict[n_pos]
                n.g = new_g
                n.parent = best_node
    return []

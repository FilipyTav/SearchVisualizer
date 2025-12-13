from src.node import Node, NodeType
from src.grid import Grid
from src.utils import Coord2D, get_neighbours
import math
import heapq


# Euclidian distance
def calc_heuristic(start: Coord2D, end: Coord2D) -> float:
    return math.sqrt((start.x - end.x) ** 2 + (start.y - end.y) ** 2)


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


# A* Search function (yields incremental steps)
def search_steps(matrix: Grid, start: Coord2D, end: Coord2D):
    start_node: Node = Node(start, 0, calc_heuristic(start, end))

    open_list: list[Node] = [start_node]
    open_dict: dict[Coord2D, Node] = {start_node.pos: start_node}
    closed_set: set[Coord2D] = set()

    path = []
    while open_list:
        best_node = heapq.heappop(open_list)

        closed_set.add(best_node.pos)

        if best_node.pos == end:
            path = reconstruct_path(best_node)
            yield open_list, closed_set, path  # Yield the final step
            break

        for n_pos in get_neighbours(
            best_node.pos, Coord2D(len(matrix.nodes), len(matrix.nodes[0]))
        ):
            if n_pos in closed_set or matrix.get(n_pos)._type == NodeType.WALL:
                continue

            new_g: float = best_node.g + calc_heuristic(best_node.pos, n_pos)
            neighbour = Node(n_pos, new_g, calc_heuristic(n_pos, end))

            if neighbour not in open_list:
                neighbour.parent = best_node
                heapq.heappush(open_list, neighbour)
                open_dict[n_pos] = neighbour
            elif new_g < open_dict[n_pos].g:
                n = open_dict[n_pos]
                n.g = new_g
                n.parent = best_node

        # Yield the current state of open and closed nodes for animation
        yield open_list, closed_set, path

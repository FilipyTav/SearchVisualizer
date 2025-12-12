from src.node import NodeType
from src.grid import Grid
from src.utils import Coord2D
from src import config, window, utils, grid, a_star

if __name__ == "__main__":
    # WIN = window.init("A* visualizer", config.WIN_WIDTH, config.WIN_WIDTH)
    start: Coord2D = Coord2D(0, 0)
    goal: Coord2D = Coord2D(4, 4)

    grid: Grid = Grid(5, 5)
    grid.set(start, NodeType.START)
    grid.set(goal, NodeType.END)

    # print(grid)
    # print(a_star.get_neighbours(goal, Coord2D(5, 5)))
    print(a_star.search(grid.nodes, start, goal))

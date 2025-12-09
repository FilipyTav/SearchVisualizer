from src.grid import Grid
from src import config, window, utils, grid

if __name__ == "__main__":
    print("hello world")
    WIN = window.init("A* visualizer", config.WIN_WIDTH, config.WIN_WIDTH)
    grid: Grid = Grid(5, 5)
    print(grid)

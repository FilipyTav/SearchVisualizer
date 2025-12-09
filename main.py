from src import config, window, utils

if __name__ == "__main__":
    print("hello world")
    WIN = window.init("A* visualizer", config.WIN_WIDTH, config.WIN_WIDTH)
    utils.print_grid(utils.gen_grid(10, 4))

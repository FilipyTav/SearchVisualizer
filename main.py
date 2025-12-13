import pygame
import sys
from src.node import NodeType
from src.grid import Grid
from src.utils import Coord2D
from src import config, window, utils, grid, a_star

if __name__ == "__main__":
    pygame.init()
    WIN = window.init("A* visualizer", config.WIN_WIDTH, config.WIN_WIDTH)
    start: Coord2D = Coord2D(0, 0)
    goal: Coord2D = Coord2D(4, 4)

    grid: Grid = Grid(5, 5)

    CELL_SIZE: tuple[float, float] = (
        config.WIN_WIDTH / grid.w,
        config.WIN_HEIGHT / grid.h,
    )
    # grid.set(start, NodeType.START)
    # grid.set(goal, NodeType.END)
    # grid.set(Coord2D(2, 1), NodeType.WALL)
    # grid.set(Coord2D(2, 2), NodeType.WALL)
    # grid.set(Coord2D(2, 3), NodeType.WALL)
    # grid.set(Coord2D(2, 4), NodeType.WALL)

    # print(grid)
    # path: list[Coord2D] = a_star.search(grid, start, goal)
    # for c in path[1:-1]:
    #     grid.set(c, NodeType.PATH)
    # print(grid)

    # start = None
    # end = None

    is_dragging: bool = False
    place_walls: bool = False
    path: list[Coord2D] = []
    running = True
    while running:
        # 1. Event Handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONUP:
                if event.button == 1:
                    is_dragging = False
            elif event.type == pygame.MOUSEMOTION:
                pixel_pos: Coord2D = Coord2D(event.pos[0], event.pos[1])

                grid_pos: Coord2D = window.get_grid_pos(
                    pixel_pos, grid.get_cell_size(WIN)
                )
                if is_dragging:
                    grid.set(grid_pos, NodeType.WALL)
            elif event.type == pygame.MOUSEBUTTONDOWN:
                pixel_pos: Coord2D = Coord2D(event.pos[0], event.pos[1])

                grid_pos: Coord2D = window.get_grid_pos(
                    pixel_pos, grid.get_cell_size(WIN)
                )

                if event.button == 1:
                    if place_walls:
                        is_dragging = True
                        grid.set(grid_pos, NodeType.WALL)
                    else:
                        grid.set(grid_pos, NodeType.START)

                # 2. Right Mouse Button
                elif event.button == 3:
                    grid.set(grid_pos, NodeType.END)

                for c in path[1:-1]:
                    if grid.get(c)._type == NodeType.PATH:
                        grid.set(c, NodeType.NORMAL)

                path = window.search_path(grid)

                if path:
                    for c in path[1:-1]:
                        grid.set(c, NodeType.PATH)

                # Validation
                # if 0 <= grid_pos.x < grid.w and 0 <= grid_pos.y < grid.h:
                #     print(f"Clicked Pixel: {pixel_pos}")
                #     print(f"Clicked Tile (Column, Row): ({grid_pos.x}, {grid_pos.y})")
                # else:
                #     print("Clicked outside the grid boundaries.")

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    grid.clear()
                    print("SPACE key was pressed down! (KEYDOWN)")
                elif event.key == pygame.K_w:
                    place_walls = not place_walls
                elif event.key == pygame.K_q:
                    print("ESCAPE pressed. Exiting...")
                    running = False

        window.draw(WIN, grid, CELL_SIZE)
        # if pygame.mouse.get_pressed()[0]: # LEFT
        # pos = pygame.mouse.get_pos()
        # row, col = get_clicked_pos(pos, ROWS, width)
        # spot = grid[row][col]
        # if not start and spot != end:
        #  start = spot
        #  start.make_start()
        #
        # elif not end and spot != start:
        #  end = spot
        #  end.make_end()
        #
        # elif spot != end and spot != start:
        #  spot.make_barrier()
        #
        # elif pygame.mouse.get_pressed()[2]: # RIGHT
        # pos = pygame.mouse.get_pos()
        # row, col = get_clicked_pos(pos, ROWS, width)
        # spot = grid[row][col]
        # spot.reset()
        # if spot == start:
        #  start = None
        # elif spot == end:
        #  end = None
        #
        # if event.type == pygame.KEYDOWN:
        # if event.key == pygame.K_SPACE and start and end:
        #  for row in grid:
        #   for spot in row:
        #    spot.update_neighbors(grid)
        #
        #  algorithm(lambda: draw(win, grid, ROWS, width), grid, start, end)
    pygame.quit()
    sys.exit()

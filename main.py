import pygame
import sys
from src.node import NodeType
from src.grid import Grid
from src.utils import Coord2D
from src import config, window, utils, grid, a_star

if __name__ == "__main__":
    pygame.init()
    WIN = window.init("A* visualizer", config.WIN_WIDTH, config.WIN_WIDTH)

    grid: Grid = Grid(50, 50)

    # For A* animation
    is_searching = False
    search_steps_gen = None
    current_step = 0  # Index of the current step in the animation

    is_dragging: bool = False
    place_walls: bool = False
    path: list[Coord2D] = []
    running = True
    while running:
        # 1. Event Handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            # --- Mouse Events ---
            elif event.type == pygame.MOUSEBUTTONUP:
                if event.button == 1:
                    is_dragging = False
                    if not is_searching:
                        path = window.update_path(grid, path)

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

                if not is_searching:
                    path = window.update_path(grid, path)

                # Validation
                # if 0 <= grid_pos.x < grid.w and 0 <= grid_pos.y < grid.h:
                #     print(f"Clicked Pixel: {pixel_pos}")
                #     print(f"Clicked Tile (Column, Row): ({grid_pos.x}, {grid_pos.y})")
                # else:
                #     print("Clicked outside the grid boundaries.")

            # --- Keyboard Events ---
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    # Reset
                    grid.clear()
                    place_walls = False
                    path = []
                    is_searching = False
                    search_steps_gen = None
                    current_step = 0

                elif event.key == pygame.K_w:
                    place_walls = not place_walls

                elif event.key == pygame.K_SPACE:
                    grid.gen_maze_dfs()
                    if not is_searching:
                        path = window.update_path(grid, path)

                elif event.key == pygame.K_a:
                    is_searching = not is_searching

                    # Trigger search (start animation)
                    if is_searching:
                        # Start search steps generator (yield steps for animation)
                        start_pos = grid.start_pos
                        end_pos = grid.end_pos
                        if start_pos and end_pos:
                            search_steps_gen = a_star.search_steps(
                                grid, start_pos, end_pos
                            )
                            current_step = 0
                        else:
                            is_searching = False

                elif event.key == pygame.K_e:
                    grid.gen_random_walls()

                elif event.key == pygame.K_q:
                    print("ESCAPE pressed. Exiting...")
                    running = False

        # --- A* Animation Logic ---
        if is_searching and search_steps_gen is not None:
            print("Searching...")
            try:
                open_list, closed_set, path = next(search_steps_gen)

                for node in open_list:
                    if node.pos != grid.start_pos and node.pos != grid.end_pos:
                        grid.set(node.pos, NodeType.OPENED)

                for node_pos in closed_set:
                    if node_pos != grid.start_pos and node_pos != grid.end_pos:
                        grid.set(node_pos, NodeType.CLOSED)

                for node in path:
                    if node != grid.start_pos and node != grid.end_pos:
                        grid.set(node, NodeType.PATH)

                # Delay to control animation speed
                pygame.time.delay(int(100 * 0.1))

            except StopIteration:
                is_searching = False

        window.draw(WIN, grid)

    pygame.quit()
    sys.exit()

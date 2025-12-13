import pygame
from pygame.surface import Surface
from src.node import NodeType
from src import a_star
from src.config import WIN_HEIGHT, WIN_WIDTH
from src.grid import Grid
from src import colors
from src.utils import Coord2D


def init(title: str, width: float, height: float) -> Surface:
    win: Surface = pygame.display.set_mode((width, height))
    pygame.display.set_caption(title)
    return win


def draw_grid(
    win: Surface, win_width: int, win_height: int, num_cols: int, num_rows: int
):
    # --- 1. Calculate Cell Gap Sizes ---

    # Vertical lines gap (cell width)
    x_gap = win_width // num_cols

    # Horizontal lines gap (cell height)
    y_gap = win_height // num_rows

    # --- 2. Draw Horizontal Lines (creating the rows) ---
    # We need num_rows + 1 lines to divide the height.
    for i in range(num_rows + 1):
        # Calculate the Y position for the line
        y = i * y_gap

        # Draw line across the full width of the window
        start_pos = (0, y)
        end_pos = (win_width, y)
        pygame.draw.line(win, colors.BLACK, start_pos, end_pos)

    # --- 3. Draw Vertical Lines (creating the columns) ---
    # We need num_cols + 1 lines to divide the width.
    for j in range(num_cols + 1):
        # Calculate the X position for the line
        x = j * x_gap

        # Draw line across the full height of the window
        start_pos = (x, 0)
        end_pos = (x, win_height)
        pygame.draw.line(win, colors.BLACK, start_pos, end_pos)


def draw(win: Surface, grid: Grid, cell_size: tuple[float, float]):
    win.fill(colors.WHITE)

    num_rows = len(grid.nodes)
    num_cols = len(grid.nodes[0])

    win_width, win_height = win.get_size()  # Get the actual window size

    # Use integer division for the official cell width/height
    cell_width = win_width // num_cols
    cell_height = win_height // num_rows

    for row in grid.nodes:
        for node in row:
            node.draw(win, (cell_width, cell_height))

    draw_grid(win, win_width, win_height, num_cols, num_rows)
    pygame.display.update()


def get_grid_pos(mouse_pos: Coord2D, tile_size: tuple[int, int]) -> Coord2D:
    return Coord2D(mouse_pos.x // tile_size[0], mouse_pos.y // tile_size[1])


def search_path(grid: Grid) -> list[Coord2D]:
    # Has start and end
    if grid.start_pos.x != -1 and grid.end_pos.x != -1:
        return a_star.search(grid, grid.start_pos, grid.end_pos)

    return []


def update_path(grid: Grid, path: list[Coord2D]) -> list[Coord2D]:
    for c in path[1:-1]:
        if grid.get(c)._type == NodeType.PATH:
            grid.set(c, NodeType.NORMAL)

    path = search_path(grid)

    if path:
        for c in path[1:-1]:
            grid.set(c, NodeType.PATH)

    return path

import pygame
from pygame.surface import Surface
from src.config import WIN_HEIGHT, WIN_WIDTH
from src.grid import Grid
from src import colors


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

    for row in grid.nodes:
        for node in row:
            node.draw(win, cell_size)

    draw_grid(win, WIN_WIDTH, WIN_HEIGHT, len(grid.nodes), len(grid.nodes[0]))
    pygame.display.update()

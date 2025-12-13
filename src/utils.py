from dataclasses import dataclass


@dataclass(frozen=True)
class Coord2D:
    x: int
    y: int


def get_neighbours(
    pos: Coord2D, matrix_size: Coord2D, include_diagonals: bool = False
) -> list[Coord2D]:
    neighbours: list[Coord2D] = []

    # Define the range for movement in the x and y directions
    # This covers [-1, 0, 1] for both dx and dy
    for dx in range(-1, 2):
        for dy in range(-1, 2):

            # 1. Skip the current position (dx=0, dy=0)
            if dx == 0 and dy == 0:
                continue

            # 2. Skip diagonals if the switch is set to False
            # Diagonals are where BOTH dx and dy are non-zero.
            if not include_diagonals and dx != 0 and dy != 0:
                continue

            new_x = pos.x + dx
            new_y = pos.y + dy

            # 3. Check bounds: 0 <= new_x < width AND 0 <= new_y < height
            if 0 <= new_x < matrix_size.x and 0 <= new_y < matrix_size.y:
                neighbours.append(Coord2D(new_x, new_y))

    return neighbours


def get_neighbours_two_steps(pos: Coord2D, matrix_size: Coord2D) -> list[Coord2D]:
    neighbours_two_steps: list[Coord2D] = []

    # Define the range for movement in the x and y directions
    # This covers the four cardinal directions: [(-2, 0), (2, 0), (0, -2), (0, 2)]
    # We use a step of 2 to jump over the intermediate wall cell.
    for dx in range(-2, 3, 2):
        for dy in range(-2, 3, 2):

            # 1. Skip the current position (dx=0, dy=0)
            if dx == 0 and dy == 0:
                continue

            # 2. Skip diagonals (where both dx and dy are non-zero)
            # This ensures only moves in the four cardinal directions (N, S, E, W)
            # are considered, which is standard for grid-based maze generation.
            if dx != 0 and dy != 0:
                continue

            new_x = pos.x + dx
            new_y = pos.y + dy

            # 3. Check bounds: 0 <= new_x < width AND 0 <= new_y < height
            if 0 <= new_x < matrix_size.x and 0 <= new_y < matrix_size.y:
                neighbours_two_steps.append(Coord2D(new_x, new_y))

    return neighbours_two_steps

from dataclasses import dataclass


@dataclass(frozen=True)
class Coord2D:
    x: int
    y: int

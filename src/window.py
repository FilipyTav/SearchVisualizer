import pygame
from pygame.surface import Surface


def init(title: str, width: float, height: float) -> Surface:
    win: Surface = pygame.display.set_mode((width, height))
    pygame.display.set_caption(title)
    return win

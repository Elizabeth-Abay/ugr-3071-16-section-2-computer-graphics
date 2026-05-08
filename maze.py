import pygame
import random

ROWS = 20
COLUMNS = 20
CELL_SIZE = 30
OFFSET = 40  # means how much the board will be set from the corner
WIDTH = COLUMNS * CELL_SIZE + OFFSET * 2
HEIGHT = ROWS * CELL_SIZE + OFFSET * 2


COLOR_BG = (20, 20, 20)
COLOR_WALL = (255, 255, 255)
COLOR_PATH = (255, 0, 0)  # Red Dot
COLOR_DEADEND = (0, 0, 255)  # Blue Dot
COLOR_GEN = (0, 255, 0)  # Green Dot (Generation Mouse)
COLOR_START_END = (255, 255, 0)  # Yellow for Goal


class Maze:
    """The Data Structure: Holds the state of the walls."""

    def __init__(self, rows, cols):
        self.R = rows
        self.C = cols
        # Requirement: northWall[R][C] and eastWall[R][C]
        # Using +1 for phantom row/column indexing (1 to R, 1 to C)
        self.northWall = [[1 for _ in range(cols + 1)] for _ in range(rows + 1)]
        self.eastWall = [[1 for _ in range(cols + 1)] for _ in range(rows + 1)]

    def remove_wall(self, r, c, nr, nc, side):
        if side == "N":
            self.northWall[r][c] = 0
        elif side == "S":
            self.northWall[nr][nc] = 0
        elif side == "E":
            self.eastWall[r][c] = 0
        elif side == "W":
            self.eastWall[r][nc] = 0

    def draw(self, screen):
        for r in range(1, self.R + 1):
            for c in range(1, self.C + 1):
                x, y = c * CELL_SIZE, r * CELL_SIZE
                if self.northWall[r][c]:
                    pygame.draw.line(screen, COLOR_WALL, (x, y), (x + CELL_SIZE, y), 2)
                if self.eastWall[r][c]:
                    pygame.draw.line(
                        screen,
                        COLOR_WALL,
                        (x + CELL_SIZE, y),
                        (x + CELL_SIZE, y + CELL_SIZE),
                        2,
                    )
                # Phantom boundaries
                if r == self.R:
                    pygame.draw.line(
                        screen,
                        COLOR_WALL,
                        (x, y + CELL_SIZE),
                        (x + CELL_SIZE, y + CELL_SIZE),
                        2,
                    )
                if c == 1:
                    pygame.draw.line(screen, COLOR_WALL, (x, y), (x, y + CELL_SIZE), 2)

import pygame
import sys

from maze import Maze
from maze_generator import MazeGenerator
from maze_solver import MazeSolver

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


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    clock = pygame.time.Clock()

    maze = Maze(ROWS, COLUMNS)
    generator = MazeGenerator(maze)
    solver = None  # Wait until generation is done

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        screen.fill(COLOR_BG)

        if not generator.is_complete:
            generator.update()
            generator.draw(screen)
        else:
            if solver is None:
                solver = MazeSolver(maze)
            solver.update()
            solver.draw(screen)

        maze.draw(screen)
        pygame.display.flip()
        clock.tick(15)


if __name__ == "__main__":
    main()

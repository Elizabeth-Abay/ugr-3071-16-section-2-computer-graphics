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
COLOR_GEN = (0, 255, 0)  # Green Dot (Generation Mouse)



class MazeGenerator:
    """Logic Class: Handles the 'Mouse' eating through walls."""

    def __init__(self, maze):
        self.maze = maze
        self.visited = [[False for _ in range(maze.C + 1)] for _ in range(maze.R + 1)]
        self.stack = []
        self.current = (random.randint(1, maze.R), random.randint(1, maze.C))
        self.visited[self.current[0]][self.current[1]] = True
        self.is_complete = False

    def update(self):
        if self.is_complete:
            return

        r, c = self.current
        neighbors = []
        directions = [(-1, 0, "N"), (1, 0, "S"), (0, -1, "W"), (0, 1, "E")]

        for dr, dc, side in directions:
            nr, nc = r + dr, c + dc
            if (
                1 <= nr <= self.maze.R
                and 1 <= nc <= self.maze.C
                and not self.visited[nr][nc]
            ):
                neighbors.append((nr, nc, side))

        if neighbors:
            nr, nc, side = random.choice(neighbors)
            self.stack.append(self.current)
            self.maze.remove_wall(r, c, nr, nc, side)

            # Addendum: 1/20 chance to create a cycle
            if random.random() < 0.05:
                self._create_random_cycle(nr, nc)

            self.current = (nr, nc)
            self.visited[nr][nc] = True
        elif self.stack:
            self.current = self.stack.pop()
        else:
            self.is_complete = True

    def _create_random_cycle(self, r, c):
        dr, dc, side = random.choice(
            [(-1, 0, "N"), (1, 0, "S"), (0, -1, "W"), (0, 1, "E")]
        )
        nr, nc = r + dr, c + dc
        if 1 <= nr <= self.maze.R and 1 <= nc <= self.maze.C:
            self.maze.remove_wall(r, c, nr, nc, side)

    def draw(self, screen):
        r, c = self.current
        pygame.draw.circle(
            screen,
            COLOR_GEN,
            (c * CELL_SIZE + CELL_SIZE // 2, r * CELL_SIZE + CELL_SIZE // 2),
            10,
        )

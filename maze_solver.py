import pygame
import random

CELL_SIZE = 30


COLOR_PATH = (255, 0, 0)  # Red Dot
COLOR_DEADEND = (0, 0, 255)  # Blue Dot


class MazeSolver:
    """Logic Class: Handles backtracking to find the path."""

    def __init__(self, maze):
        self.maze = maze
        self.visited = [[False for _ in range(maze.C + 1)] for _ in range(maze.R + 1)]
        self.start = (random.randint(1, maze.R), random.randint(1, maze.C))
        self.end = (random.randint(1, maze.R), random.randint(1, maze.C))
        while self.end == self.start:
            self.end = (random.randint(1, maze.R), random.randint(1, maze.C))

        self.stack = [self.start]
        self.dead_ends = []
        self.is_complete = False

    def update(self):
        if self.is_complete or not self.stack:
            return

        r, c = self.stack[-1]
        self.visited[r][c] = True

        if (r, c) == self.end:
            self.is_complete = True
            return

        moves = []
        for dr, dc, side in [(-1, 0, "N"), (1, 0, "S"), (0, -1, "W"), (0, 1, "E")]:
            nr, nc = r + dr, c + dc
            if 1 <= nr <= self.maze.R and 1 <= nc <= self.maze.C:
                if not self.visited[nr][nc] and self._can_pass(r, c, nr, nc, side):
                    moves.append((nr, nc))

        if moves:
            self.stack.append(random.choice(moves))
        else:
            self.dead_ends.append(self.stack.pop())

    def _can_pass(self, r, c, nr, nc, side):
        if side == "N":
            return self.maze.northWall[r][c] == 0
        if side == "S":
            return self.maze.northWall[nr][nc] == 0
        if side == "E":
            return self.maze.eastWall[r][c] == 0
        if side == "W":
            return self.maze.eastWall[r][nc] == 0
        return False

    def draw(self, screen):
        # Draw Goals
        for node, color in [(self.start, (0, 150, 0)), (self.end, (150, 0, 0))]:
            r, c = node
            pygame.draw.rect(
                screen,
                color,
                (c * CELL_SIZE + 4, r * CELL_SIZE + 4, CELL_SIZE - 8, CELL_SIZE - 8),
            )

        # Blue Dead Ends
        for r, c in self.dead_ends:
            pygame.draw.circle(
                screen,
                COLOR_DEADEND,
                (c * CELL_SIZE + CELL_SIZE // 2, r * CELL_SIZE + CELL_SIZE // 2),
                5,
            )

        # Red Current Path
        for r, c in self.stack:
            pygame.draw.circle(
                screen,
                COLOR_PATH,
                (c * CELL_SIZE + CELL_SIZE // 2, r * CELL_SIZE + CELL_SIZE // 2),
                8,
            )

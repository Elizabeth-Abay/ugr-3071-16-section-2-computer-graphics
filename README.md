# Elizabeth Abay Zewdie
# UGR/3071/16
# SECTION 2

# Maze Generator & Solver

A Python-based graphical application that demonstrates procedural maze generation using a Depth-First Search (DFS)  and an automated pathfinding solver using Backtracking.

# Features

- Dynamic Generation: Watch the "mouse" eat through walls in real-time.
- Proper Maze Logic: Ensures every cell is reachable via a unique, winding path (a Spanning Tree).
- Cycle Injection: Implements the "1-in-20" rule to break walls randomly, creating cycles that challenge traditional solvers.
- Visual Pathfinding: A red-dot solver explores the maze, marking dead ends with blue dots as it backtracks.

# How It Works

# 1. Maze Generation (The "Mouse")
The generation follows a Randomized Depth-First Search algorithm:
- The Data Structure: The maze is represented by two 2D arrays, `northWall[R][C]` and `eastWall[R][C]`, including phantom rows and columns to handle the maze boundaries.
- The Stack: The mouse starts at a random cell. It pushes candidates onto a Stack when multiple unvisited neighbors are available.
- Wall Removal: As the mouse moves, it "eats" through walls by updating the integrity values in the wall arrays.
- Backtracking: When hitting a dead end (a cell with no unvisited neighbors), the mouse pops the stack to return to the last available branch.

# 2. Maze Traversal (The Solver)
Once the maze is generated, a "Red Dot" solver finds a path between two random interior points: the end solution is represented by a red square
- Algorithm: Uses a backtracking approach. If the solver moves into a dead end, it marks the cell with a Blue Dot and pops its position from the path stack.
- Cycle Handling: Since some walls are removed randomly to create cycles, the solver tracks `visited` cells to prevent infinite loops.


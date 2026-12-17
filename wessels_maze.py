# -*- coding: utf-8 -*-
"""
Created on Wed Dec 16 16:29:41 2026

@author: matth
"""

# -*- coding: utf-8 -*-
"""
Created on Tue Dec 15 15:35:56 2026

@author: wesse
"""

from collections import deque

import numpy as np
from maze_env import make_maze, plot_maze


def way_out(maze, start):
    """Find the shortest path from start to an open edge cell using BFS."""

    start = tuple(int(value) for value in start)
    rows, cols = maze.shape

    directions = [
        (-1, 0),  # up
        (1, 0),   # down
        (0, -1),  # left
        (0, 1)    # right
    ]

    queue = deque([start])
    previous = {start: None}
    exit_position = None

    while queue:
        row, col = queue.popleft()

        # An open cell on the edge is an exit
        if (
            row == 0
            or row == rows - 1
            or col == 0
            or col == cols - 1
        ):
            exit_position = (row, col)
            break

        for dr, dc in directions:
            new_row = row + dr
            new_col = col + dc
            new_position = (new_row, new_col)

            # Check that the position is inside the maze
            if not (0 <= new_row < rows and 0 <= new_col < cols):
                continue

            # Skip walls and positions already visited
            if maze[new_row, new_col] or new_position in previous:
                continue

            queue.append(new_position)
            previous[new_position] = (row, col)

    if exit_position is None:
        raise ValueError("No exit is reachable from the start")

    # Follow the previous positions from the exit back to the start
    path = []
    current = exit_position

    while current is not None:
        path.append(current)
        current = previous[current]

    path.reverse()
    return np.array(path)


# This example runs only when you run Wessels_maze.py directly.
# Importing Wessels_maze in your time graph only loads way_out.
if __name__ == "__main__":
    maze, start = make_maze(21, seed=10)

    path = way_out(maze, start)

    print("Starting position:", start)
    print("Exit position:", path[-1])
    print("Shortest path:", len(path) - 1, "steps")

    fig = plot_maze(maze, start)
    plot_maze(maze, start, path=path, fig=fig)
# -*- coding: utf-8 -*-
"""
Created on Wed Dec 16 14:01:10 2026

@author: matth
"""

# -*- coding: utf-8 -*-
"""
Created on Tue Dec 15 19:25:04 2026

@author: matth
"""

import numpy as np
from maze_env import make_maze, plot_maze
import matplotlib.pyplot as plt
import time


def check(path, start, maze):
    """Checks whether the maze path is correct."""
    valid = True

    if path[0, 0] != start[0] or path[0, 1] != start[1]:
        valid = False
        print("start")

    if (
        path[-1, 0] != 0
        and path[-1, 1] != 0
        and path[-1, 0] != n - 1
        and path[-1, 1] != n - 1
    ):
        valid = False
        print("end")

    for index, loc in enumerate(path):
        if maze[loc[0], loc[1]]:
            valid = False
            print("wall")

        if index == 0:
            continue

        if (
            abs(path[index - 1, 0] - loc[0]) > 1
            or abs(path[index - 1, 1] - loc[1]) > 1
        ):
            print(path[index - 1] - loc)
            valid = False
            print("max")

    return valid


def end(maze):
    """Determines the endpoint."""
    n = maze.shape[0]

    for i in range(n - 1):
        if maze[0, i] == False:
            end_cords = [0, i]
            break

        if maze[i, 0] == False:
            end_cords = [i, 0]
            break

        if maze[i, n - 1] == False:
            end_cords = [i, n - 1]
            break

        if maze[n - 1, i] == False:
            end_cords = [n - 1, i]
            break

    return end_cords


def up(loc):
    return loc + np.array([-1, 0])


def down(loc):
    return loc + np.array([1, 0])


def left(loc):
    return loc + np.array([0, -1])


def right(loc):
    return loc + np.array([0, 1])


def way_out(maze, start, fig):
    eindpunt = end(maze)
    loc = start

    pad = [loc]
    geweest = [tuple(loc)]

    while tuple(loc) != tuple(eindpunt):
        opties = np.array([up(loc), down(loc), left(loc), right(loc)])

        afstand = np.hypot(
            opties[:, 0] - eindpunt[0],
            opties[:, 1] - eindpunt[1]
        )

        volgorde = np.argsort(afstand)
        opties = opties[volgorde]

        for stap in opties:
            rij, kolom = stap

            if maze[rij, kolom] == False and tuple(stap) not in geweest:
                loc = stap
                pad.append(loc)
                geweest.append(tuple(loc))
                break
        else:
            pad.pop()
            loc = pad[-1]

        # Move the marker and refresh the plot
        plot_maze(maze, loc, fig=fig)


    return np.array(pad)


n = 101
seed = None
maze, start = make_maze(n=n, seed=seed)

# Create the figure before the solver starts
fig = plot_maze(maze, start)

start_time = time.perf_counter()
path = way_out(maze, start, fig)
end_time = time.perf_counter()

# Show the full path and leave the marker at the endpoint
plot_maze(maze, path[-1], path=path, fig=fig)

print(check(path, start, maze))
print("t = ", end_time - start_time)
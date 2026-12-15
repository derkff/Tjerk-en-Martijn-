# -*- coding: utf-8 -*-
"""
Created on Wed Dec  2 17:59:59 2026

@author: matth
"""

import numpy as np
from maze_env import make_maze, plot_maze

n = 7
seed = 2
maze, start = make_maze(n=n, seed=seed)
path = np.array([[3,3], [3,2], [3,1], [4,1], [5,1], [6,1]])

fig = plot_maze(maze, start, path)

def check(path, start, maze):
    
    """ checks wheter the maze path is correct. 
    input: path, start, maze
    if correct:
        returns 'True'
    if incorrect: 
        returns 'False' and the reason why.
    """    
    
    valid = True


    if path[0,0] != start[0] or path[0,1] != start[1]:
        valid = False
        print('start')
        
    if path[-1, 0] != 0 and path[-1, 1] != 0 and path[-1,0] != n-1 and path[-1,1] != n-1:
        valid = False
        print('end')
        
    for index, loc in enumerate(path):
        if maze[loc[0], loc[1]]:
            valid = False
            print('wall')

        if index == 0:
            continue
        
        if abs(path[index-1, 0] - loc[0]) > 1 or abs(path[index-1, 1] - loc[1]) > 1:
            valid = False
            print(path[index-1] - loc)
            print('max')
    return valid


def up(loc):
    return loc + [1,0]

def down(loc):
    return loc + [-1,0]

def left(loc):
    return loc + [0,-1]

def right(loc):
    return loc + [0,1]






# -*- coding: utf-8 -*-
"""
Created on Wed Dec  2 17:59:59 2026

@author: matth
"""

import numpy as np
from maze_env import make_maze, plot_maze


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
    return (loc[0] - 1, loc[1])

def down(loc):
    return loc + np.array([1,0])

def left(loc):
    return loc + np.array([0,-1])

def right(loc):
    return loc + np.array([0,1])

def end(maze):
    """ calculates the locations of the end of the maze, 
    returns the coordinates """
    
    for i in range(n-1):
        if maze[0,i] == False: 
            end_cords = [0, i]
            break 
        
        if maze[i,0] == False:
            end_cords = [i, 0]
            break 
        
        if maze[i, n-1] == False:
            end_cords = [i, n-1]
            break
        
        if maze[n-1, i] == False:
            end_cords = [n-1, i]
            break
    
    
    return end_cords

def opties(maze, loc):
    opties = np.array([])
    
    if maze[up(loc)] == False:
        opties.append(up(loc))
    
    if maze[right(loc)] == False:
        opties.append(right(loc))
    
    if maze[down(loc)] == False:
        opties.append(down(loc))
        
    if maze[left(loc)] == False:
        opties.append(left(loc))
    
    return opties 


n = 7
seed = 3
maze, start = make_maze(n=n, seed=seed)
path = np.array([start, left(start)])

fig = plot_maze(maze, start, path)







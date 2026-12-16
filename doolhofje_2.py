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

def end(maze):
    """ bepaalt eindpunt """
    n = maze.shape[0]
    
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

def up(loc):
    " retuns the same coordinates put + [-1,0]"
    return (loc + np.array([-1, 0]))

def down(loc):
    " retuns the same coordinates put + [1,0]"
    return loc + np.array([1,0])

def left(loc):
    " retuns the same coordinates put + [0,-1]"
    return loc + np.array([0,-1])

def right(loc):
    " retuns the same coordinates put + [0,1]"
    return loc + np.array([0,1])

def way_out(maze, start):
    """solves with an algorithm the maze, 
    input: 
        - maze(Boolean)
        - start coordinates
    output: 
        - the path
        """
    
    
    #Startwaarden
    eindpunt = end(maze)
    loc = start 
    
    #Lijsten
    pad = [loc]
    geweest = [tuple(loc)]
    
    
    #Uitweg vinden
    while tuple(loc) != tuple(eindpunt):
        opties = np.array([up(loc), down(loc), left(loc), right(loc)])
        afstand = np.hypot(
            opties[:, 0] - eindpunt[0],
            opties[:, 1] - eindpunt[1])

        volgorde = np.argsort(afstand)
        opties = opties[volgorde] 
        
       #Alle richtingen checken    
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
    return np.array(pad)
    



n = 101
seed = 2
maze, start = make_maze(n=n, seed=seed)

start_time = time.perf_counter()

path = way_out(maze, start)

end_time = time.perf_counter()

fig = plot_maze(maze, start)
plot_maze(maze, start, path=path, fig=fig)
print(check(path, start, maze))
print('t = ', end_time - start_time)

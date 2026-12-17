# -*- coding: utf-8 -*-
"""
Created on Wed Dec  9 15:05:43 2026

@author: tomjd
"""

import time
import numpy as np
from maze_env import make_maze, plot_maze

# Settings --------------------------------------

maze_size = 1001

# Functies --------------------------------------

def check_path(maze, path, start):
    
    finish = find_exit(maze)
    start_pos = (start[0], start[1])
    
    start_path = (path[0][0], path[0][1])
    end_path = (path[-1][0], path[-1][1])
    
    if start_path != start_pos:
        return False, "Path does not start at the start"
    
    if end_path != finish:
        return False, "Path does not end at the finish"
    
    prev_loc = start_path
    visited = []
    
    
    for tile in path[1:]:
        
        
        tile_loc = (tile[0], tile[1])
        
        if tile_loc in visited:
            return False, "Path revisits a location"
        
        visited.append(tile_loc)
        
        loc_diff_x = abs(tile[0] - prev_loc[0])
        loc_diff_y = abs(tile[1] - prev_loc[1])
        
        total_loc_diff = loc_diff_x + loc_diff_y
                
        if total_loc_diff != 1:
            return False, "Path is not continuous"
        
        if maze[tile_loc]:
            return False, "Path intersects a wall"
        
        prev_loc = tile_loc
        
    return True, "Path is valid!"


def find_exit(maze):
    n_rows, n_cols = maze.shape

    for c in range(n_cols):
        
        if not maze[0, c]:
            return (0, c)
        
        if not maze[n_rows - 1, c]:
            return (n_rows - 1, c)

    for r in range(1, n_rows - 1):
        
        if not maze[r, 0]:
            return (r, 0)
        
        if not maze[r, n_cols - 1]:
            return (r, n_cols - 1)

    print("Uh oh, geen exit gevonden")



def pos_up(pos):
    
    new_pos = pos[0]-1, pos[1]
    return new_pos

def pos_down(pos):
    
    new_pos = pos[0]+1, pos[1]
    return new_pos

def pos_right(pos):
    
    new_pos = pos[0], pos[1]+1
    return new_pos

def pos_left(pos):
    
    new_pos = pos[0], pos[1]-1
    return new_pos





def calc_h(pos, finish):
    
    dist = abs(pos[0] - finish[0]) + abs(pos[1] - finish[1])
    
    return dist
    



def find_best_tile(open_tiles):
    
    best_idx = open_tiles.index(min(open_tiles))

    return best_idx



def way_out(maze, start):
    
    start_pos = (start[0], start[1])
    finish = find_exit(maze)

    
    g_values = np.full(maze.shape, np.inf)
    g_values[start_pos] = 0

    h_start = calc_h(start_pos, finish)
    f_start = h_start
    
# Entry format: [f, h, g, pos, parent]
    open_tiles = [[f_start, h_start, 0, start_pos, None]]
    came_from = {}
    
    while True:
        
        best_idx = find_best_tile(open_tiles)

        f_curr, h_curr, current_g, current_loc, parent_loc = open_tiles.pop(best_idx)       
        
        
        came_from[current_loc] = parent_loc

        if current_loc == finish:
            break        
        
        neighbors = [
            pos_up(current_loc),
            pos_down(current_loc),
            pos_left(current_loc),
            pos_right(current_loc)
        ]
        

        
        for tile in neighbors:
            
            if maze[tile]:
                continue
            
            nb_coords = (tile[0], tile[1])
            next_g = current_g + 1            
            
            if next_g < g_values[nb_coords]:
                
                g_values[nb_coords] = next_g
                h_nb = calc_h(nb_coords, finish)
                f_nb = next_g + h_nb
                came_from[nb_coords] = current_loc
                open_tiles.append([f_nb, h_nb, next_g, nb_coords, current_loc])
    
    
    curr = finish
    path_list = [list(curr)]
    
    while curr != start_pos:
        
        curr = came_from[curr]
        path_list.append(list(curr))
    
    path_list = np.array(path_list[::-1])

    return path_list





if __name__ == "__main__":
    maze_size = 1001
    maze, start = make_maze(n=maze_size, seed=None, loop_probability=0.1)

    start_time = time.perf_counter()
    path = way_out(maze, start)
    end_time = time.perf_counter()
    print(end_time - start_time)

    valid, path_error = check_path(maze, path, start)
    if not valid:
        raise ValueError(path_error)
    print(path_error)

    fig = plot_maze(maze, start)
    plot_maze(maze, start, path=path, fig=fig)

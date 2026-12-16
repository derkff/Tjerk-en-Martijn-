# -*- coding: utf-8 -*-
"""
Created on Tue Dec 15 20:22:08 2026

@author: matth
"""

import numpy as np
import matplotlib.pyplot as plt
from maze_env import make_maze, plot_maze
import time

from doolhofje import way_out


amount = 30

n_values = []
time_values = []


for n in np.array(range(2*amount))*2 +7:
    n_duur = []
    for i in range(20):
        maze, start = make_maze(n, None)
            
        time_start = time.perf_counter()
            
        way_out(maze, start)
            
        time_end = time.perf_counter()
        duur_per_n = time_end - time_start 
        n_duur.append(duur_per_n)
    
    duur = np.mean(n_duur)
    
    print(n)
    n_values.append(n)
    time_values.append(duur)
    
print(n_values)
print(time_values)

plt.plot(n_values, time_values, 'o')
plt.grid(True)
plt.xlabel('n waardes')
plt.ylabel('tijd waardes')
plt.grid(True)



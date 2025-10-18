import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from solution import solve as solve_opt
from solution_bf import solve as solve_bf

n, W = 6, 4
P = [0, 1, 1, 2, 3, 0]
T = [1, 2, 4, 6, 7, 10]

print("Running Run 01 Test...!")

print("Optimized solution output:")
solve_opt(n, W, P, T) 

print("Brute-force solution output:")
solve_bf(n, W, P, T)   

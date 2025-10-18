from generator import generate_random_case
from solution import solve as solve_opt
from solution_bf import solve as solve_bf

n, W, P, T = generate_random_case(100, 1000)

print("Optimized solution output:")
solve_opt(n, W, P, T)

print("Brute-force solution output:")
solve_bf(n, W, P, T)

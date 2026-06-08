"""Headless demo for pathfinding and simple agent stepping.

Run with: PYTHONPATH=. python scripts/demo_pathfinding.py
"""
import random
from src.ai.pathfinding import AStarPathfinding, a_star
from src.entities.predator import Predator
from src.entities.prey import Prey


def print_grid(grid):
    for row in grid:
        print(''.join('#' if c==1 else '.' for c in row))


def demo_a_star():
    cols, rows = 10, 10
    # reproducible obstacle layout
    random.seed(0)
    grid = [[0 for _ in range(cols)] for _ in range(rows)]
    # place some walls
    for x, y in [(3, y) for y in range(1,9) if y!=4] + [(6, y) for y in range(2,8) if y!=6]:
        grid[y][x] = 1

    start = (0, 0)
    goal = (9, 9)
    print("Grid:")
    print_grid(grid)

    print('\nA* (function) path:')
    path = a_star(start, goal, grid, cols, rows)
    print(path)

    print('\nAStarPathfinding.find_path (wrapper):')
    pf = AStarPathfinding()
    path2 = pf.find_path(start, goal, grid, cols, rows)
    print(path2)


def demo_agents():
    print('\nAgent stepping demo:')
    predator = Predator(0, 0, 24)
    prey = Prey(5, 5, 24)
    print(f'Initial predator: {predator.position}, prey: {prey.position}')
    for step in range(8):
        # headless minimal updates
        predator.update(prey)
        prey.update(predator)
        print(f'Step {step+1}: predator={predator.position}, prey={prey.position}')


if __name__ == '__main__':
    demo_a_star()
    demo_agents()

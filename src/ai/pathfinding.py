"""Pathfinding utilities: A* and BFS reachable used by GridMap and Predator.

This module exports a_star(start, goal, grid, cols, rows) which returns a
list of cell coordinates from start to goal (inclusive) or [] if none.
It also provides bfs_reachable to detect connected component sizes for
prey heuristics.
"""

import heapq
from collections import deque


def a_star(start, goal, grid, cols, rows):
    # start and goal are (x,y)
    def h(a, b):
        return abs(a[0] - b[0]) + abs(a[1] - b[1])

    open_heap = []
    heapq.heappush(open_heap, (h(start, goal), 0, start))
    came_from = {}
    gscore = {start: 0}

    visited = set()

    while open_heap:
        f, g, current = heapq.heappop(open_heap)
        if current in visited:
            continue
        visited.add(current)

        if current == goal:
            # reconstruct
            path = [current]
            while current in came_from:
                current = came_from[current]
                path.append(current)
            path.reverse()
            return path

        x, y = current
        for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nx, ny = x + dx, y + dy
            if 0 <= nx < cols and 0 <= ny < rows and grid[ny][nx] == 0:
                neighbor = (nx, ny)
                tentative = g + 1
                if tentative < gscore.get(neighbor, float('inf')):
                    came_from[neighbor] = current
                    gscore[neighbor] = tentative
                    heapq.heappush(open_heap, (tentative + h(neighbor, goal), tentative, neighbor))

    return []


class AStarPathfinding:
    """Simple wrapper class providing a find_path API used by older tests.

    find_path(start, goal, grid=None, cols=None, rows=None)
    If grid/cols/rows are omitted, a small empty grid is assumed and a
    Manhattan-straight path will be returned if possible.
    """
    def find_path(self, start, goal, grid=None, cols=None, rows=None):
        # If no grid provided, assume a sufficiently large empty grid
        if grid is None or cols is None or rows is None:
            # determine bounds so start/goal fit
            max_x = max(start[0], goal[0]) + 1
            max_y = max(start[1], goal[1]) + 1
            cols = max(max_x, 10)
            rows = max(max_y, 10)
            grid = [[0 for _ in range(cols)] for _ in range(rows)]

        return a_star(start, goal, grid, cols, rows)


def bfs_reachable(start, grid, cols, rows):
    """Return the set of cells reachable from start using BFS (4-neighbors)."""
    sx, sy = start
    if not (0 <= sx < cols and 0 <= sy < rows) or grid[sy][sx] == 1:
        return set()
    q = deque()
    q.append((sx, sy))
    seen = {(sx, sy)}
    while q:
        x, y = q.popleft()
        for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nx, ny = x + dx, y + dy
            if 0 <= nx < cols and 0 <= ny < rows and grid[ny][nx] == 0 and (nx, ny) not in seen:
                seen.add((nx, ny))
                q.append((nx, ny))
    return seen
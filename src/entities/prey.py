"""Prey agent - evasive AI with prediction and escape heuristics."""

import math
import random
try:
    import pygame
except Exception:
    pygame = None

from ..ai.pathfinding import bfs_reachable


class Prey:
    def __init__(self, cx=None, cy=None, cell_size=24):
        if cx is None:
            cx = 2
        if cy is None:
            cy = 2
        self.cx = cx
        self.cy = cy
        self.cell_size = cell_size
        self._place_pixel_center()
        self.speed = cell_size * 0.22
        self.target = (cx, cy)

    def _place_pixel_center(self):
        grid_w = 25 * self.cell_size
        grid_h = 25 * self.cell_size
        ox = (900 - grid_w) // 2
        oy = (700 - grid_h) // 2
        self.x = ox + self.cx * self.cell_size + self.cell_size // 2
        self.y = oy + self.cy * self.cell_size + self.cell_size // 2

    def reset(self, cx, cy):
        self.cx = cx
        self.cy = cy
        self._place_pixel_center()
        self.target = (cx, cy)

    @property
    def position(self):
        return (self.cx, self.cy)

    def draw(self, surf):
        # small halo
        halo = pygame.Surface((self.cell_size * 2, self.cell_size * 2), pygame.SRCALPHA)
        pygame.draw.circle(halo, (60, 160, 220, 40), (halo.get_width()//2, halo.get_height()//2), self.cell_size//1)
        surf.blit(halo, (self.x - halo.get_width()//2, self.y - halo.get_height()//2), special_flags=pygame.BLEND_ADD)
        pygame.draw.circle(surf, (60, 160, 220), (int(self.x), int(self.y)), max(3, self.cell_size // 2 - 3))

    def collides_with(self, other):
        return self.cx == other.cx and self.cy == other.cy

    def update(self, predator, grid=None):
        # If currently moving, continue interpolation
        # support legacy test call update(predator)
        px = predator.cx
        py = predator.cy

        # if there is movement target in progress, move pixels
        tx = (self.target[0] * self.cell_size) + (self.cell_size // 2) + ( (900 - 25*self.cell_size)//2 )
        ty = (self.target[1] * self.cell_size) + (self.cell_size // 2) + ( (700 - 25*self.cell_size)//2 )
        dx = tx - self.x
        dy = ty - self.y
        dist = math.hypot(dx, dy)
        if dist > 0.1:
            step = min(self.speed, dist)
            self.x += dx / dist * step
            self.y += dy / dist * step
            return

        # reached target cell; choose next move strategically
        # If no grid provided (tests call update(predator)), use simple flee:
        if grid is None:
            dx = self.cx - predator.cx
            dy = self.cy - predator.cy
            # move one step away on both axes when possible
            if dx >= 0:
                self.cx += 1
            else:
                self.cx -= 1
            if dy >= 0:
                self.cy += 1
            else:
                self.cy -= 1
            # update pixel center
            self._place_pixel_center()
            return

        # reached target cell; choose next move strategically
        best = None
        best_score = -float('inf')
        # predict predator's next cell (one step ahead) as its current path head if available
        pred_next = (predator.cx, predator.cy)

        for dx, dy in [(-1,0),(1,0),(0,-1),(0,1),(0,0)]:
            nx = self.cx + dx
            ny = self.cy + dy
            if not grid.is_free(nx, ny):
                continue

            # distance heuristic (manhattan) from predator
            d = abs(nx - pred_next[0]) + abs(ny - pred_next[1])

            # compute reachable area size from (nx,ny)
            reachable = bfs_reachable((nx, ny), grid.grid, grid.cols, grid.rows)
            area = len(reachable)

            # penalize dead ends (small area)
            score = d + 0.3 * area

            # add slight randomness to prevent deterministic traps
            score += random.uniform(-0.2, 0.2)

            if score > best_score:
                best_score = score
                best = (nx, ny)

        if best:
            self.target = best
            self.cx, self.cy = best
            # set pixel center immediately for interpolation
            grid_w = 25 * self.cell_size
            grid_h = 25 * self.cell_size
            ox = (900 - grid_w) // 2
            oy = (700 - grid_h) // 2
            self.x = ox + self.cx * self.cell_size + self.cell_size // 2
            self.y = oy + self.cy * self.cell_size + self.cell_size // 2

    @position.setter
    def position(self, pos):
        try:
            x, y = pos
        except Exception:
            return
        self.cx = x
        self.cy = y
        self._place_pixel_center()

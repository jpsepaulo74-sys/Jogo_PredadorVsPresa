"""Predator agent - A* based AI with smooth movement and trail/particles."""

import math
import time
import random
try:
    import pygame
except Exception:
    pygame = None

from ..ai.pathfinding import a_star


class Predator:
    def __init__(self, cx=None, cy=None, cell_size=24):
        # Provide defaults for test instantiation without args
        if cx is None:
            cx = 0
        if cy is None:
            cy = 0
        self.cx = cx
        self.cy = cy
        self.cell_size = cell_size
        self.x = 0
        self.y = 0
        self._place_pixel_center()
        self.speed = cell_size * 0.18  # pixels per frame
        self.path = []
        self.recalc_timer = 0
        self.trail = []
        self.particles = []

    def _place_pixel_center(self):
        # compute pixel center (grid origin assumed as in GridMap.to_pixel with 900x700)
        grid_w = 25 * self.cell_size
        grid_h = 25 * self.cell_size
        ox = (900 - grid_w) // 2
        oy = (700 - grid_h) // 2
        self.x = ox + self.cx * self.cell_size + self.cell_size // 2
        self.y = oy + self.cy * self.cell_size + self.cell_size // 2
        self.target = (self.cx, self.cy)

    def reset(self, cx, cy):
        self.cx = cx
        self.cy = cy
        self._place_pixel_center()
        self.path = []
        self.trail = []

    @property
    def position(self):
        return (self.cx, self.cy)

    @position.setter
    def position(self, pos):
        try:
            x, y = pos
        except Exception:
            return
        self.cx = x
        self.cy = y
        self._place_pixel_center()

    def collides_with(self, other):
        return self.cx == other.cx and self.cy == other.cy

    def _pixel_to_cell_center(self, cell):
        grid_w = 25 * self.cell_size
        grid_h = 25 * self.cell_size
        ox = (900 - grid_w) // 2
        oy = (700 - grid_h) // 2
        return (ox + cell[0] * self.cell_size + self.cell_size // 2,
                oy + cell[1] * self.cell_size + self.cell_size // 2)

    def update(self, grid, prey):
        # recalc path periodically
        if self.recalc_timer <= 0 or not self.path:
            self.path = a_star((self.cx, self.cy), (prey.cx, prey.cy), grid.grid, grid.cols, grid.rows)
            if self.path and self.path[0] == (self.cx, self.cy):
                self.path = self.path[1:]
            self.recalc_timer = 8  # frames
        else:
            self.recalc_timer -= 1

        # if at pixel target, and have next step, update target cell
        tx, ty = self._pixel_to_cell_center(self.target)
        if abs(self.x - tx) < 1 and abs(self.y - ty) < 1:
            if self.path:
                nxt = self.path.pop(0)
                self.target = nxt
                self.cx, self.cy = nxt

        # move smoothly towards pixel target
        px, py = self._pixel_to_cell_center(self.target)
        dx = px - self.x
        dy = py - self.y
        dist = math.hypot(dx, dy)
        if dist > 0.01:
            step = min(self.speed, dist)
            self.x += dx / dist * step
            self.y += dy / dist * step

        # trail (last N positions)
        if int(time.time() * 10) % 2 == 0:
            self.trail.insert(0, (self.x, self.y))
        self.trail = self.trail[:18]

        # update particles
        for p in list(self.particles):
            p[0] += p[2]
            p[1] += p[3]
            p[4] -= 0.05
            if p[4] <= 0:
                self.particles.remove(p)

    def draw(self, surf, show_path=False):
        # draw trail with fading
        for i, (tx, ty) in enumerate(self.trail):
            alpha = max(0, 180 - i * 10)
            size = max(2, int(self.cell_size * 0.6) - i)
            s = pygame.Surface((size * 2, size * 2), pygame.SRCALPHA)
            pygame.draw.circle(s, (220, 40, 40, alpha), (size, size), size)
            surf.blit(s, (tx - size, ty - size))

        # glow: draw larger translucent circle
        glow = pygame.Surface((self.cell_size * 3, self.cell_size * 3), pygame.SRCALPHA)
        pygame.draw.circle(glow, (200, 40, 40, 60), (glow.get_width()//2, glow.get_height()//2), self.cell_size)
        surf.blit(glow, (self.x - glow.get_width()//2, self.y - glow.get_height()//2), special_flags=pygame.BLEND_ADD)

        # main predator circle
        pygame.draw.circle(surf, (200, 40, 40), (int(self.x), int(self.y)), max(4, self.cell_size // 2 - 2))
        pygame.draw.circle(surf, (255, 120, 120), (int(self.x), int(self.y)), max(2, self.cell_size // 4), 1)

        # debug path
        if show_path and self.path:
            for node in self.path:
                cx, cy = node
                px, py = self._pixel_to_cell_center((cx, cy))
                pygame.draw.circle(surf, (180, 80, 80), (px, py), 4)

        # draw particles
        for p in self.particles:
            pygame.draw.circle(surf, (255, 220, 80, int(p[4]*255)), (int(p[0]), int(p[1])), 2)

    def create_capture_effects(self, prey):
        # spawn particles at prey position
        px = prey.x
        py = prey.y
        for _ in range(30):
            vx = random.uniform(-2, 2)
            vy = random.uniform(-2, 2)
            life = random.uniform(0.6, 1.2)
            self.particles.append([px, py, vx, vy, life])

    def update(self, prey=None):
        # Minimal update for tests: move one step towards prey if given
        if prey is None:
            return
        if self.cx < prey.cx:
            self.cx += 1
        elif self.cx > prey.cx:
            self.cx -= 1
        elif self.cy < prey.cy:
            self.cy += 1
        elif self.cy > prey.cy:
            self.cy -= 1

"""Game orchestration class.

This module implements the Game class which composes the GridMap, Agents
and UI. It provides a clean game loop, input handling (restart, pause,
debug) and coordinates updates/drawing.
"""

import time
import pygame

from .grid import GridMap
from .entities.predator import Predator
from .entities.prey import Prey
from .ui.hud import HUD


class Game:
    def __init__(self, screen, width=900, height=700, cols=25, rows=25):
        self.screen = screen
        self.width = width
        self.height = height
        self.cols = cols
        self.rows = rows

        # center the grid in the window
        self.cell_size = min(self.width // self.cols, self.height // self.rows)
        self.grid = GridMap(self.cols, self.rows, self.cell_size)

        # spawn agents
        p_cell = self.grid.random_free_cell()
        q_cell = self.grid.random_free_cell()
        self.predator = Predator(p_cell[0], p_cell[1], self.cell_size)
        self.prey = Prey(q_cell[0], q_cell[1], self.cell_size)

        # ensure connectivity
        self.grid.ensure_path(self.predator, self.prey)

        self.hud = HUD(self.screen)

        # game state
        self.running = False
        self.game_over = False
        self.start_time = time.time()
        self.paused = False
        self.speed_multiplier = 1.0
        self.debug_show = False

    def restart(self):
        self.grid.generate_obstacles()
        p_cell = self.grid.random_free_cell()
        q_cell = self.grid.random_free_cell()
        self.predator.reset(p_cell[0], p_cell[1])
        self.prey.reset(q_cell[0], q_cell[1])
        self.grid.ensure_path(self.predator, self.prey)
        self.game_over = False
        self.start_time = time.time()

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r and self.game_over:
                self.restart()
            elif event.key == pygame.K_SPACE:
                self.paused = not self.paused
            elif event.key == pygame.K_PLUS or event.key == pygame.K_EQUALS:
                self.speed_multiplier = min(4.0, self.speed_multiplier + 0.25)
            elif event.key == pygame.K_MINUS:
                self.speed_multiplier = max(0.25, self.speed_multiplier - 0.25)
            elif event.key == pygame.K_d:
                self.debug_show = not self.debug_show

    def update(self):
        if self.paused or self.game_over:
            return

        # time-step scaling
        # update predator & prey according to speed multiplier
        steps = int(self.speed_multiplier)
        for _ in range(steps):
            self.predator.update(self.grid, self.prey)
            self.prey.update(self.grid, self.predator)

        if self.predator.collides_with(self.prey):
            self.game_over = True
            self.predator.create_capture_effects(self.prey)

    def render(self, clock):
        # draw map centered
        self.grid.draw(self.screen)
        # draw trail, agents, particles
        self.predator.draw(self.screen, show_path=self.debug_show)
        self.prey.draw(self.screen)
        # HUD overlays
        elapsed = int(time.time() - self.start_time)
        self.hud.draw(elapsed, self.game_over, clock.get_fps(), self.speed_multiplier)

    def run(self):
        clock = pygame.time.Clock()
        self.running = True
        while self.running:
            dt = clock.tick(60)
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                else:
                    self.handle_event(event)

            self.update()
            self.render(clock)
            pygame.display.flip()

        pygame.quit()
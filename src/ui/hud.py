"""HUD module - displays time, FPS, status and small panel.

This HUD is intentionally minimal and stylized to match the dark theme.
"""

import pygame


class HUD:
    def __init__(self, screen):
        self.screen = screen
        self.font = pygame.font.SysFont(None, 22)

    def draw(self, time_survived, game_over, fps, speed):
        # top-left stats
        txt_time = self.font.render(f"Survived: {time_survived}s", True, (220, 220, 220))
        txt_fps = self.font.render(f"FPS: {int(fps)}", True, (180, 180, 180))
        txt_speed = self.font.render(f"Speed: x{speed}", True, (180, 180, 180))
        self.screen.blit(txt_time, (14, 12))
        self.screen.blit(txt_fps, (14, 36))
        self.screen.blit(txt_speed, (14, 60))

        if game_over:
            # draw centered game over panel
            w, h = 420, 140
            cx = (self.screen.get_width() - w)//2
            cy = (self.screen.get_height() - h)//2
            panel = pygame.Surface((w, h), pygame.SRCALPHA)
            panel.fill((10, 10, 14, 220))
            # title
            title = pygame.font.SysFont(None, 36).render("GAME OVER", True, (240, 200, 80))
            info = pygame.font.SysFont(None, 22).render("Press R to restart", True, (200, 200, 200))
            panel.blit(title, (w//2 - title.get_width()//2, 20))
            panel.blit(info, (w//2 - info.get_width()//2, 72))
            self.screen.blit(panel, (cx, cy))
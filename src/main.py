import pygame
from .game import Game


def main():
    pygame.init()
    screen = pygame.display.set_mode((900, 700))
    pygame.display.set_caption("Predador vs Presa: Survival AI")
    game = Game(screen, width=900, height=700, cols=25, rows=25)
    game.run()


if __name__ == '__main__':
    main()
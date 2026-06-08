def random_choice(choices):
    import random
    return random.choice(choices)

def check_collision(rect1, rect2):
    return rect1.colliderect(rect2)

def clamp(value, min_value, max_value):
    return max(min_value, min(value, max_value))

def distance(point1, point2):
    return ((point1[0] - point2[0]) ** 2 + (point1[1] - point2[1]) ** 2) ** 0.5

def load_image(path):
    import pygame
    return pygame.image.load(path).convert_alpha()
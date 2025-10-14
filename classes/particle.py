import random
import pygame

class Particle:
    def __init__(self, x, y, spread):
        self.x = x + random.uniform(-spread, spread)
        self.y = y + random.uniform(-spread, spread)
        self.lifetime = 60
        self.size = 5

    def update(self):
        self.lifetime -= 5

    def draw(self, window, render_pos_x):
        color = (255, 255, 255)
        position = (self.x - render_pos_x, self.y)
        size = self.lifetime / 5
        pygame.draw.circle(window, color, position, size)
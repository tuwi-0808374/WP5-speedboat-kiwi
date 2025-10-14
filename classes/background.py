import os

import pygame

class Background:
    def __init__(self, screen):
        self.screen = screen
        source_file_dir = os.path.dirname(os.path.abspath(__file__))
        self.sprite = pygame.image.load(os.path.join(source_file_dir, '../assets/sprites/water-7434530_640.png'))
        self.sprite_width = 640

    def draw(self, player_x):
        for i in range(3):
            x_pos = i * self.sprite_width - (player_x % self.sprite_width)
            self.screen.blit(self.sprite, (x_pos, 0))
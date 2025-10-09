import os

import pygame

class Background:
    def __init__(self, screen):
        self.screen = screen
        image_path = "assets/sprites/water-7434530_640.png"
        if os.path.exists(image_path):
            self.sprite = pygame.image.load(image_path).convert_alpha()
        else:
            print(f"File {image_path} not found")
        self.sprite_width = 640

    def draw(self, player_x):
        for i in range(3):
            x_pos = i * self.sprite_width - (player_x % self.sprite_width)
            self.screen.blit(self.sprite, (x_pos, 0))
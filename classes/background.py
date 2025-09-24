import pygame

class Background:
    def __init__(self, screen):
        self.screen = screen
        self.sprite = pygame.image.load('assets/sprites/water-7434530_640.png').convert_alpha()
        self.sprite_width = 640

    def draw(self, player_x):
        for i in range(3):
            x_pos = i * self.sprite_width - (player_x % self.sprite_width)
            self.screen.blit(self.sprite, (x_pos, 0))
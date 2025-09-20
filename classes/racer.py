import pygame
import constants

class Racer(pygame.sprite.Sprite):
    def __init__(self, position, screen):
        super().__init__()
        self.image = pygame.Surface((50, 50))  # Simpele rechthoek
        self.image.fill((255, 255, 255))  # Witte speedboot
        self.rect = self.image.get_rect()
        self.rect.topleft = position
        self.screen = screen
        self.velocity = [0, 0]
        self.max_speed = 10
        self.acceleration = 0.2
        self.name = "Racer"
        self.sprite_width = 50
        self.sprite_height = 50

    def update(self):
        self.rect.x += self.velocity[0]
        self.rect.y = max(0, min(self.rect.y, constants.SCREEN_HEIGHT - 30))

    def draw(self, render_pos):
        pass
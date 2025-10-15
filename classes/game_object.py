from abc import ABC, abstractmethod
import pygame
import constants

class GameObject(ABC, pygame.sprite.Sprite):
    def __init__(self, position, screen):
        super().__init__()
        self.image = pygame.Surface((constants.TILE_SIZE, constants.TILE_SIZE))
        self.image.fill((255, 255, 255))
        self.rect = self.image.get_rect()
        self.rect.topleft = position
        self.screen = screen
        self.name = "Game Object"
        self.sprite_width = 50
        self.sprite_height = 50

    @abstractmethod
    def draw(self, screen, render_pos):
        pass
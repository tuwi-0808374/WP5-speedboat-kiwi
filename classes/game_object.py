import pygame
import constants
from classes.player import Player

class GameObject(pygame.sprite.Sprite):
    def __init__(self, position, screen, target):
        super().__init__()
        self.image = pygame.Surface((constants.TILE_SIZE, constants.TILE_SIZE))
        self.image.fill((255, 255, 255))
        self.rect = self.image.get_rect()
        self.rect.topleft = position
        self.screen = screen
        self.name = "Game Object"
        self.sprite_width = 50
        self.sprite_height = 50
        self.target = target

    def game_object_collision(self):
        if self.rect.colliderect(self.target.rect):
            print("Game Object Collision")
            return True
        return False

    def update(self):
        pass

    def draw(self, render_pos):
        pass
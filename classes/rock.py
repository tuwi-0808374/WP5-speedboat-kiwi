import os
from classes.game_object import GameObject
import pygame

class Rock(GameObject):
    def __init__(self, position, screen):
        super().__init__(position, screen)
        self.name = "Rock"
        self.image.fill((123, 255, 123))

        source_file_dir = os.path.dirname(os.path.abspath(__file__))
        self.sprite_image = pygame.image.load(os.path.join(source_file_dir, '../assets/sprites/rock_block.png'))


    def draw(self, screen, render_pos):
        screen.blit(self.sprite_image.convert_alpha(), render_pos)
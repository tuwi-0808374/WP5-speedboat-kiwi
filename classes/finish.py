import os

from classes.game_object import GameObject
import pygame

class Finish(GameObject):
    def __init__(self, position, screen, target):
        super().__init__(position, screen, target)
        self.name = "Finish"
        self.image.fill((100, 55, 200))
        source_file_dir = os.path.dirname(os.path.abspath(__file__))
        self.sprite_image = pygame.image.load(os.path.join(source_file_dir, '../assets/sprites/finish_line_block.png'))


    def draw(self, screen, render_pos):
        screen.blit(self.sprite_image.convert_alpha(), render_pos)
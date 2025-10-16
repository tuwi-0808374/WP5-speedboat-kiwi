import os
from classes.game_object import GameObject
from classes.player import Player
import pygame

class Rock(GameObject):
    def __init__(self, position, screen, target):
        super().__init__(position, screen, target)
        self.name = "Rock"
        self.image.fill((123, 255, 123))

        source_file_dir = os.path.dirname(os.path.abspath(__file__))
        self.sprite_image = pygame.image.load(os.path.join(source_file_dir, '../assets/sprites/rock_block.png'))


    def draw(self, screen, render_pos):
        screen.blit(self.sprite_image.convert_alpha(), render_pos)

    def update(self):
        for target in self.target:
            if self.rect.colliderect(target.rect):
                print(f"{self.name} collided with {target.name}")
                target.collision_response()




        # if self.game_object_collision():
        #     self.target.collision_response()
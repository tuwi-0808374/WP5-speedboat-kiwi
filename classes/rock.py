from classes.game_object import GameObject
from classes.player import Player
import pygame

class Rock(GameObject):
    def __init__(self, position, screen, target):
        super().__init__(position, screen, target)
        self.name = "Rock"
        self.image.fill((123, 255, 123))

    def update(self):
        for target in self.target:
            if self.rect.colliderect(target.rect):
                print(f"{self.name} collided with {target.name}")
                target.collision_response()




        # if self.game_object_collision():
        #     self.target.collision_response()
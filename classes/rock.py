from classes.game_object import GameObject
import pygame

class Rock(GameObject):
    def __init__(self, position, screen, target):
        super().__init__(position, screen, target)
        print(target.position_x)
        self.name = "Rock"
        self.image.fill((123, 255, 123))
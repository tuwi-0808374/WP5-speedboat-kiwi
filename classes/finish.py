from classes.game_object import GameObject
import pygame

class Finish(GameObject):
    def __init__(self, position, screen):
        super().__init__(position, screen)
        self.name = "Finish"
        self.image.fill((100, 55, 200))
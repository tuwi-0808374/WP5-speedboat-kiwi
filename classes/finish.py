from classes.game_object import GameObject
import pygame

class Finish(GameObject):
    def __init__(self, position, screen, target):
        super().__init__(position, screen, target)
        self.name = "Finish"
        self.image.fill((100, 55, 200))
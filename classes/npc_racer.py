from classes.racer import Racer
import pygame
import time
import random
from classes.enums import Difficulty

class Npc(Racer):
    def __init__(self, position, screen, name, difficulty):
        super().__init__(position, screen)
        self.image.fill((255, 255, 0))
        self.name = name
        self.hit_chance =0
        self.difficulty = difficulty
        self.top_vision_square = pygame.Rect
        self.middle_vision_square = pygame.Rect
        self.bottom_vision_square = pygame.Rect

    def set_difficulty(self):
        print(self.difficulty,"test")
        if self.difficulty == Difficulty.EASY:
            self.hit_chance = 80
        elif self.difficulty == Difficulty.NORMAL:
            self.hit_chance = 50
        elif self.difficulty == Difficulty.HARD:
            self.hit_chance = 20

    def draw_vision_square(self, x, y):
        self.top_vision_square = pygame.Rect((int(x), int(y) - 60), (300, 50))
        self.middle_vision_square = pygame.Rect((int(x), int(y)), (300, 50))
        self.bottom_vision_square = pygame.Rect((int(x), int(y) + 60), (300, 50))

        # for testing show hitbox
        # pygame.draw.rect(self.screen, (255, 0, 0), self.top_vision_square)
        # pygame.draw.rect(self.screen, (0, 0, 0), self.middle_vision_square)
        # pygame.draw.rect(self.screen, (0, 0, 255), self.bottom_vision_square)

    def brain(self,game_object_list):
        self.move_right()
        # print(self.hit_chance)
        if self.top_vision_square.collidelist(game_object_list) >= 0:
            if self.randomised_hit_chance():
                self.move_down()

        if self.bottom_vision_square.collidelist(game_object_list) >= 0:
            if self.randomised_hit_chance():
                self.move_down()

        if self.middle_vision_square.collidelist(game_object_list) >= 0:
            if self.randomised_hit_chance():
                self.move_up()


    def randomised_hit_chance(self):
        if random.randrange(100) < self.hit_chance:
            return True
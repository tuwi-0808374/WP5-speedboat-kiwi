from pygame.time import get_ticks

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
        self.previous_movement_timer = pygame.time.get_ticks()
        self.in_the_way = False
        self.vertical_acceleration = 5

    def set_difficulty(self):
        if self.difficulty == Difficulty.EASY:
            self.hit_chance = 60
        elif self.difficulty == Difficulty.NORMAL:
            self.hit_chance = 20
        elif self.difficulty == Difficulty.HARD:
            self.hit_chance = 5

    def draw_vision_square(self, x, y):
        self.top_vision_square = pygame.Rect((int(x), int(y) - 60), (200, 50))
        self.middle_vision_square = pygame.Rect((int(x), int(y)), (250, 50))
        self.bottom_vision_square = pygame.Rect((int(x), int(y) + 60), (200, 50))

        # for testing show hitbox
        # pygame.draw.rect(self.screen, (255, 0, 0), self.top_vision_square)
        # pygame.draw.rect(self.screen, (0, 0, 0), self.middle_vision_square)
        # pygame.draw.rect(self.screen, (0, 0, 255), self.bottom_vision_square)

    def brain(self,screen ,game_object_list):
        # https://www.reddit.com/r/pygame/comments/144ihia/asynchronous_event_handling_example/

        # if self.name == "npc2":
        self.move_right()
        current_time = pygame.time.get_ticks()
        if current_time- self.previous_movement_timer >= 20:
            if random.randrange((self.hit_chance * 30)) < self.hit_chance:
                print(self.name, "choice")
                random.choice((self.move_up, self.move_down))()
            # if self.name == "npc2": print("current", current_time)
            if self.middle_vision_square.collidelist(game_object_list) >= 0:
                in_the_way = True
            else:
                in_the_way = False

            if in_the_way:
                if self.top_vision_square.collidelist(game_object_list) >= 0 or self.bottom_vision_square.collidelist(game_object_list) >= 0:
                    if not self.randomised_hit_chance():
                        self.move_according_current_position(self.rect.y,screen,game_object_list)
                else:
                    if not self.randomised_hit_chance():
                        random.choice((self.move_up, self.move_down))()
            self.previous_movement_timer = current_time

    def move_according_current_position(self,y,screen,game_object_list):
        if y <= screen//2:
            if self.top_vision_square.collidelist(game_object_list)>=0 or y != 0:
                self.move_down()
            else:
                self.move_up()
        elif y > screen//2:
            if self.bottom_vision_square.collidelist(game_object_list)>=0 or y != screen-30:
                self.move_up()
            else:
                self.move_down()

    def randomised_hit_chance(self):
        if random.randrange(100) < self.hit_chance:
            return True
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
        self.in_the_way = False
    def set_difficulty(self):
        if self.difficulty == Difficulty.EASY:
            self.hit_chance = 80
        elif self.difficulty == Difficulty.NORMAL:
            self.hit_chance = 50
        elif self.difficulty == Difficulty.HARD:
            self.hit_chance = 20

    def draw_vision_square(self, x, y):
        self.top_vision_square = pygame.Rect((int(x), int(y) - 60), (300, 50))
        self.middle_vision_square = pygame.Rect((int(x), int(y)), (500, 50))
        self.bottom_vision_square = pygame.Rect((int(x), int(y) + 60), (300, 50))

        # for testing show hitbox
        pygame.draw.rect(self.screen, (255, 0, 0), self.top_vision_square)
        pygame.draw.rect(self.screen, (0, 0, 0), self.middle_vision_square)
        pygame.draw.rect(self.screen, (0, 0, 255), self.bottom_vision_square)

    def brain(self, game_object_list):
        # https://www.reddit.com/r/pygame/comments/144ihia/asynchronous_event_handling_example/
        self.move_right()
        # print(self.hit_chance)
        # if random.randrange(10000) < (self.hit_chance * 10):
        #     print("flavorful movement")
        #     random.choice((self.move_up,self.move_down))()



        if self.middle_vision_square.collidelist(game_object_list) >= 0:
            # if not self.randomised_hit_chance():
            in_the_way = True
            # self.move_according_current_position(self.rect.y)
            # self.move_up()
        else:
            in_the_way = False

        if in_the_way:
            if self.top_vision_square.collidelist(game_object_list) >= 0:
                # if not self.randomised_hit_chance():
                self.move_according_current_position(self.rect.y)

            elif self.bottom_vision_square.collidelist(game_object_list) >= 0:
                # if not self.randomised_hit_chance():
                self.move_according_current_position(self.rect.y)

            else:
                random.choice((self.move_up, self.move_down))()

    def move_according_current_position(self,y):
        pass
        if y < 100:
            self.move_down()
        elif y > 500:
            self.move_up()
    def randomised_hit_chance(self):
        if random.randrange(100) < self.hit_chance:
            return True
        else:
            print("no")
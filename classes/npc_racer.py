from classes.racer import Racer
import pygame

class Npc(Racer):
    def __init__(self, position, screen, name, difficulty):
        super().__init__(position, screen)
        self.image.fill((255, 255, 0))
        self.name = name
        self.difficulty = difficulty
        self.hit_chance = 0
        self.vision_square = pygame.Rect

    def set_difficulty(self):
        if self.difficulty == "easy":
            self.hit_chance = 80
        elif self.difficulty == "medium":
            self.hit_chance = 50
        elif self.difficulty == "hard":
            self.hit_chance = 20

    def draw_vision_square(self, adjusted_x):
        self.vision_square = pygame.Rect((int(adjusted_x + 300), int(self.position_y)), (50, 50))
        pygame.draw.rect(self.screen, (0, 0, 0), self.vision_square)

    # def check_for_obsticals(self):


    def brain(self):
        self.draw_vision_square(self.position_x)
        self.move_right()
        if self.vision_square.colliderect:
            # print(self.vision_square)
            # self.move_down()
            pass



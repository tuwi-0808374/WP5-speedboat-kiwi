from classes.racer import Racer
import pygame
import random
from classes.enums import Difficulty
class Npc(Racer):
    def __init__(self, position, screen, name, difficulty):
        super().__init__(position, screen)
        self.image.fill((255, 255, 0))
        self.name = name
        self.hit_chance =0
        self.difficulty = difficulty
        self.path = []
        self.screen_height = screen.get_height()
        self.previous_movement_timer = pygame.time.get_ticks()
        self.in_the_way = False
        self.ray_points = int(screen.get_height() / 50)
        self.vision_square = pygame.Rect
        self.vision_square_list = []
        self.current_target = [self.rect.x, self.rect.y]

    def set_difficulty(self):
        if self.difficulty == Difficulty.EASY:
            self.hit_chance = 60
        elif self.difficulty == Difficulty.NORMAL:
            self.hit_chance = 20
        elif self.difficulty == Difficulty.HARD:
            self.hit_chance = 5

    def draw_vision_square(self, x, y):
        self.vision_square = pygame.Rect((int(x)+250, int(y)), (50, 50))
        pygame.draw.rect(self.screen, (255, 0, 0), self.vision_square)

    def draw_vision_squares(self,vision_x,game_object_list):

        vision_square_list = []
        for i in range(self.ray_points):
            vision_square_list.append(pygame.Rect((int(vision_x), int(self.screen_height/self.ray_points*  i)), (50,50)))
        # for testing show hitbox
        possible_path = []
        for s in vision_square_list:
            if s.collidelist(game_object_list) < 0:
                possible_path.append(s)
        return possible_path


    def brain(self, screen ,game_object_list):
        # https://www.reddit.com/r/pygame/comments/144ihia/asynchronous_event_handling_example/
        self.move_right()
        if random.randrange((self.hit_chance * 30)) < self.hit_chance:
            self.velocity[1]=0
            random.choice((self.move_up, self.move_down))()

        if self.vision_square.collidelist(game_object_list) >=0:
            possible_path = self.draw_vision_squares(self.vision_square.x, game_object_list)
            self.move_according_current_position(possible_path)



    def move_according_current_position(self,vision_list):
        path = []
        for check in vision_list:
            path.append([check[0],check[1],abs(self.rect.y -check[1])])
            path.sort(key=lambda x: x[2])
        self.current_target =  [path[0][0],path[0][1]]
        if self.current_target[1] != self.rect.y:
            if self.current_target[1] < self.rect.y:
                if self.velocity[1] > 0: self.velocity[1] = 0
                self.move_up()
            elif self.current_target[1] > self.rect.y:
                if self.velocity[1] < 0: self.velocity[1] = 0
                self.move_down()
        else:
            self.velocity[1] = 0


    def randomised_hit_chance(self):
        if random.randrange(100) < self.hit_chance:
            return True
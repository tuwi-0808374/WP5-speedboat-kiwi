import pygame

from classes.npc_classes.npc_racer import Npc_racer
import random

class EasyNpc(Npc_racer):
    def __init__(self, position, screen, name):
        super().__init__(position, screen, name)
        self.movement_chance = 50
        self.last_move_time=0

    def brain(self,game_object_list):
        current_time =  pygame.time.get_ticks()
        self.move_right()

        if current_time - self.last_move_time >= 1000:
            self.last_move_time = current_time
            self.randomised_movement()

    def randomised_movement(self):
        self.move_right()
        if random.randrange(1,100) < self.movement_chance:
            self.velocity[1]=0
            random.choice((self.move_up, self.move_down))()
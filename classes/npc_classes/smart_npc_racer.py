from classes.npc_classes.npc_racer import NpcRacer
import pygame
from abc import ABC, abstractmethod

class SmartNpc(NpcRacer):
    def __init__(self, position, screen, name):
        super().__init__(position, screen,name)
        self.path = []
        self.hit_chance:int
        self.screen_height = screen.get_height()
        self.ray_points:int
        self.vision_square:pygame.Rect
        self.vision_square_list:list
        self.current_target:list


    # draws square that detects if a rock is infront of the boat

    @abstractmethod
    def draw_vision_square(self, x, y):
        pass

    #creates row of vision squares across y-axis that give back if a possible path

    @abstractmethod
    def draw_row_vision_squares(self,vision_x,game_object_list):
        pass

    @abstractmethod
    def brain(self,game_object_list):
        pass

    @abstractmethod
    def move_according_current_position(self,vision_list):
        pass

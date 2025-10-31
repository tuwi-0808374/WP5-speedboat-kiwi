from abc import ABC, abstractmethod
from classes.racer import Racer
import constants


class Npc_racer(ABC,Racer):
    def __init__(self, position:tuple, screen:tuple, name:str):
        super().__init__(position, screen)
        self.image.fill((255, 255, 0))
        self.name = name

    @abstractmethod
    def brain(self,game_objects_list:list):
        pass
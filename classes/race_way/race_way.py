from abc import ABC, abstractmethod
import constants
from classes.level_block import LevelBlock


class RaceWay(ABC):
    def __init__(self, level_data, length: int):
        self.level_data = level_data
        self.length = length
        self.level_blocks = []
        self.generate_race_way()

    @abstractmethod
    def generate_race_way(self):
        pass

    def get_finish_block(self):
        new_block = LevelBlock(constants.FINISH_BLOCK["layout"], constants.FINISH_BLOCK["difficulty"])
        return new_block

    def get_start_block(self):
        new_block = LevelBlock(constants.START_BLOCK["layout"], constants.START_BLOCK["difficulty"])
        return new_block
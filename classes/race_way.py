from abc import ABC, abstractmethod

import constants
from classes.enums import Difficulty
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

    # def generate_race_way(self):
    #     pool = []
    #     self.race_way.append(self.get_start_block())
    #     if self.difficulty == Difficulty.EASY:
    #         for level_block in self.level_blocks:
    #
    #             if level_block.difficulty == self.difficulty:
    #                 pool.append(level_block)
    #
    #     elif self.difficulty == Difficulty.NORMAL:
    #         for level_block in self.level_blocks:
    #
    #             if level_block.difficulty == Difficulty.EASY:
    #
    #                 if random.randint(1,10) < 3:
    #                     pool.append(level_block)
    #             if level_block.difficulty == self.difficulty:
    #                 pool.append(level_block)
    #
    #     elif self.difficulty == Difficulty.HARD:
    #         for level_block in self.level_blocks:
    #             if level_block.difficulty == Difficulty.EASY:
    #                 if random.randint(1,10) < 2:
    #                     pool.append(level_block)
    #             if level_block.difficulty == Difficulty.NORMAL:
    #                 if random.randint(1,10) < 4:
    #                     pool.append(level_block)
    #             if level_block.difficulty == self.difficulty:
    #                 pool.append(level_block)
    #
    #     for i in range(self.length):
    #         self.race_way.append(random.choice(pool))
    #     self.race_way.append(self.get_finish_block())
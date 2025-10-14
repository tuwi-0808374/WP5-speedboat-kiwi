import random

from classes.level_block import LevelBlock
from classes.enums import Difficulty
import constants


class LevelManager:
    def __init__(self):
        self.level_blocks = []
        self.load_level_data()

    def load_level_data(self):
        for block in constants.LEVEL_BLOCK_LAYOUTS:
            new_block = LevelBlock(block["layout"], block["difficulty"])
            self.level_blocks.append(new_block)

    def generate_race_way(self, length: int, difficulty: Difficulty):
        race_way = []
        pool = []
        race_way.append(self.get_start_block())
        if difficulty == Difficulty.EASY:
            for level_block in self.level_blocks:

                if level_block.difficulty == difficulty:
                    pool.append(level_block)

        elif difficulty == Difficulty.NORMAL:
            for level_block in self.level_blocks:

                if level_block.difficulty == Difficulty.EASY:

                    if random.randint(1,10) < 3:
                        pool.append(level_block)
                if level_block.difficulty == difficulty:
                    pool.append(level_block)

        elif difficulty == Difficulty.HARD:
            for level_block in self.level_blocks:
                if level_block.difficulty == Difficulty.EASY:
                    if random.randint(1,10) < 2:
                        pool.append(level_block)
                if level_block.difficulty == Difficulty.NORMAL:
                    if random.randint(1,10) < 4:
                        pool.append(level_block)
                if level_block.difficulty == difficulty:
                    pool.append(level_block)

        for i in range(length):
            race_way.append(random.choice(pool))
        race_way.append(self.get_finish_block())
        return race_way

    def get_finish_block(self):
        new_block = LevelBlock(constants.FINISH_BLOCK["layout"], constants.FINISH_BLOCK["difficulty"])
        return new_block

    def get_start_block(self):
        new_block = LevelBlock(constants.START_BLOCK["layout"], constants.START_BLOCK["difficulty"])
        return new_block
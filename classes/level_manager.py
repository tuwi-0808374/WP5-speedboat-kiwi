import random

from classes.level_block import LevelBlock, Difficulty


class LevelManager:
    def __init__(self, level_blocks):
        self.level_blocks = level_blocks

    def define_boundaries(self):
        pass

    def generate_race_way(self, length: int, difficulty: Difficulty):
        race_way = []
        pool = []
        for level_block in self.level_blocks:
            if level_block.difficulty == difficulty:
                pool.append(level_block)
        for i in range(length):
            race_way.append(random.choice(pool))
        return race_way

    def set_finish_line(self):
        pass

    def set_start_position(self):
        pass
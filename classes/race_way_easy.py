import random
from classes.enums import Difficulty
from classes.race_way import RaceWay


class RaceWayEasy(RaceWay):
    def generate_race_way(self):
        pool = []
        self.level_blocks.append(self.get_start_block())

        for block in self.level_data:

            if block.difficulty == Difficulty.EASY:
                pool.append(block)

        for i in range(self.length):
            self.level_blocks.append(random.choice(pool))
        self.level_blocks.append(self.get_finish_block())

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
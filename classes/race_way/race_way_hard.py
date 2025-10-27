import random
from classes.enums import Difficulty
from classes.race_way.race_way import RaceWay


class RaceWayHard(RaceWay):
    def generate_race_way(self):
        pool = []
        self.level_blocks.append(self.get_start_block())

        for block in self.level_data:
            if block.difficulty == Difficulty.EASY:
                if random.randint(1,10) < 2:
                    pool.append(block)
            if block.difficulty == Difficulty.NORMAL:
                if random.randint(1,10) < 4:
                    pool.append(block)
            if block.difficulty == Difficulty.HARD:
                pool.append(block)

        for i in range(self.length):
            self.level_blocks.append(random.choice(pool))
        self.level_blocks.append(self.get_finish_block())
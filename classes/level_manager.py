from classes.level_block import LevelBlock
from classes.enums import Difficulty
import constants
from classes.race_way_easy import RaceWayEasy


class LevelManager:
    def __init__(self):
        self.level_data = []
        self.load_level_data()

    def load_level_data(self):
        for block in constants.LEVEL_BLOCK_LAYOUTS:
            new_block = LevelBlock(block["layout"], block["difficulty"])
            self.level_data.append(new_block)

    def create_race_way(self, length: int, difficulty: Difficulty):
        if difficulty == Difficulty.EASY:
            return RaceWayEasy(self.level_data, length)
        return None

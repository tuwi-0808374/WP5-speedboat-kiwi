from enum import Enum



class Difficulty(Enum):
    EASY = 0
    NORMAL = 1
    HARD = 2

class LevelBlock:
    def __init__(self, layout, difficulty):
        self.layout = layout
        self.difficulty = difficulty


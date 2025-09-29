from enum import Enum



class Difficulty(Enum):
    NORMAL = 0
    LOW = 1
    MEDIUM = 2
    HIGH = 3

class LevelBlock:
    def __init__(self):
        self.layout = [[]]
        self.difficulty = Difficulty.NORMAL


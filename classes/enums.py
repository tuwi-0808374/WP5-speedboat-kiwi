from enum import Enum

class Difficulty(Enum):
    EASY = 0
    NORMAL = 1
    HARD = 2

class GameState(Enum):
    MAIN_MENU = 0
    GAME_PLAY = 1
    PLAYER_FINISHED = 2
    COUNT_DOWN = 3
    END_SCREEN = 4
from classes.npc_racer import Npc
from constants import Difficulty

import pytest
import pygame

class TestGameManager():
    def __init__(self):
        self.set_difficulty = Difficulty.EASY

@pytest.fixture
def npc_racer():
    pygame.init()
    screen = pygame.display.set_mode((100, 100))
    game_manager = TestGameManager()
    npc = Npc((0, 0), screen, 'test racer', difficulty=game_manager.set_difficulty)
    yield npc
    pygame.quit()


def test_set_difficulty(npc_racer):
    npc_racer.set_difficulty()
    assert npc_racer.hit_chance == 80, "npc got difficulty from gamemanager"


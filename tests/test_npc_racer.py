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

def test_randomised_hit_chance(npc_racer):
    amount_right = []
    npc_racer.set_difficulty()
    for x in range(10):
        amount = 0
        for i in range(10000):
            if npc_racer.randomised_hit_chance():
                amount += 1
        if amount > 7000 and amount < 10000:
            amount_right.append(True)
        else:
            amount_right.append(False)
    # 9 / 10 moeten goed zijn,
    # stel dat er een onmogelijk lage kans
    # dat er eentje alleen maar goed was of alleen maar fout filtert deze het er uit
    assert sum(amount_right) >= 9, "the random hit chance works"

from classes.npc_racer import Npc
from classes.enums import *
import pytest
import pygame


@pytest.fixture
def npc_racer():
    pygame.init()
    screen = pygame.display.set_mode((100, 100))
    npc = Npc((0, 0),screen, name="npc_test", difficulty=Difficulty.EASY)
    yield npc
    pygame.quit()


def test_set_difficulty(npc_racer):
    npc_racer.set_difficulty()
    assert npc_racer.hit_chance == 80, "npc got difficulty from gamemanager"


import pytest
import pygame
from classes.game_manager import GameManager
from classes.player import Player
from classes.npc_racer import Npc
from classes.finish import Finish
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, TILE_SIZE, Difficulty

@pytest.fixture
def setup():
    pygame.init()
    game_manager = GameManager()
    yield game_manager
    pygame.quit()

def test_finish_line(setup):
    for sprite in setup.finish_objects:
        assert isinstance(sprite, Finish), "Manager has finish line"


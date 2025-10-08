import pytest
import pygame
from classes.game_manager import GameManager
from classes.finish import Finish
from classes.game_object import GameObject

@pytest.fixture
def setup():
    pygame.init()
    game_manager = GameManager()
    game_manager.run()
    yield game_manager
    pygame.quit()

def test_finish_line(setup):
    for sprite in setup.finish_objects:
        assert isinstance(sprite, Finish), "Manager has finish line"

def test_game_objects(setup):
    for sprite in setup.game_objects:
        assert isinstance(sprite, GameObject), "The game has game objects"

def test_game_has_racers(setup):
    assert len(setup.npc_racers) > 0, "Game has npc racers"
    assert len(setup.all_racers) > 0, "Game has all racers"

def test_racers_finished(setup):
    setup.player.finished = True
    for npc in setup.npc_racers:
        npc.finished = True
    assert setup.all_racers_finished(), "All racers has finished"


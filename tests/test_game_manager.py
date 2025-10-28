import pytest
import pygame

from classes.enums import Difficulty, GameState
from classes.game_manager import GameManager
from classes.finish import Finish
from classes.game_object import GameObject
from classes.race_way.race_way import RaceWay
from classes.race_way.race_way_easy import RaceWayEasy
from classes.race_way.race_way_hard import RaceWayHard
from classes.race_way.race_way_normal import RaceWayNormal


@pytest.fixture
def setup():
    pygame.init()
    game_manager = GameManager()
    yield game_manager
    pygame.quit()

def test_finish_line(setup):
    """Test if the game has a finishline"""
    for sprite in setup.finish_objects:
        assert isinstance(sprite, Finish), "Manager has finish line"

def test_game_objects(setup):
    """Test if the game as gameobjects"""
    for sprite in setup.game_objects:
        assert isinstance(sprite, GameObject), "The game has game objects"

def test_game_has_racers(setup):
    """Test if the game as racers"""
    assert len(setup.npc_racers) > 0, "Game has npc racers"
    assert len(setup.all_racers) > 0, "Game has all racers"

def test_racers_finished(setup):
    """Test if all racers are finished"""
    setup.player.finished = True
    for npc in setup.npc_racers:
        npc.finished = True
    assert setup.all_racers_finished(), "All racers has finished"

def test_racers_not_finished(setup):
    """Test if some racer are not finished"""
    setup.player.finished = False
    for npc in setup.npc_racers:
        npc.finished = True

    assert setup.all_racers_finished() == False, "All racers has not finished"

def test_valid_race_way_created(setup):
    """Test if valid race way is created"""
    raceway = setup.level_manager.create_race_way(123, Difficulty.HARD)
    assert isinstance(raceway, RaceWayHard), "The game has created raceway of the Hard subclass"
    assert not isinstance(raceway, RaceWayNormal)
    assert isinstance(raceway, RaceWay)
    assert not isinstance(raceway, RaceWayEasy)

def test_player_ranking(setup):
    """Test if the ranking works correctly"""
    temp_x = 0
    for npc in setup.npc_racers:
        npc.rect.x = temp_x
        temp_x += 100
    setup.player.rect.x = temp_x
    assert setup.get_player_rank() == 1, "The player has ranked 1"

def test_player_rank_is_last(setup):
    """Test if the player has ranked last"""
    temp_x = 100
    for npc in setup.npc_racers:
        npc.rect.x = temp_x
        temp_x += 100
    setup.player.rect.x = 0
    assert setup.get_player_rank() == len(setup.all_racers), "The player has ranked last"

def test_count_down(setup):
    """Test if after the countdown the race is started"""
    setup.game_state.set_state(GameState.COUNT_DOWN)
    assert setup.game_state.get_state() == GameState.COUNT_DOWN, "The game should in countdown state"
    setup.count_down = 0
    setup.update()
    assert setup.game_state.get_state() == GameState.GAME_PLAY, "The game should be in gameplay state"
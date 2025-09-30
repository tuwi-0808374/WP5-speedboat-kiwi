from classes.game_object import GameObject
import pygame
import pytest

# @pytest.fixture
# def game_object():
#     pygame.init()
#     screen = pygame.display.set_mode((100, 100))
#     o = GameObject((0,0),screen)
#     yield o
#     pygame.quit()

def test_check_collision_type(game_object):
    game_object.check_collision_type()
    assert game_response == slow_racer, 'dan is het correct'
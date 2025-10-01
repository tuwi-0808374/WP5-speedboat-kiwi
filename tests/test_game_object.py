from classes.game_object import GameObject
from classes.player import Player
import pygame
import pytest

@pytest.fixture
def game_object_collision():
    pygame.init()
    screen = pygame.display.set_mode((100, 100))
    player = Player((0, 0), screen)
    gameobject = GameObject((0,0),screen)
    yield gameobject
    pygame.quit()

def test_check_collision_type():
    game_response = game_object_collision()
    assert game_response == True, 'dan is het correct'
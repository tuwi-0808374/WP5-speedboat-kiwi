from classes.game_object import GameObject
from classes.player import Player
import pygame
import pytest

@pytest.fixture
def game_object():
    pygame.init()
    screen = pygame.display.set_mode((100, 100))
    player = Player((0, 0), screen)
    gameobject = GameObject((0,0),screen,player)
    yield gameobject
    pygame.quit()

@pytest.fixture
def game_object_collision():
    pygame.init()
    screen = pygame.display.set_mode((100, 100))
    player = Player((0, 0), screen)
    gameobject = GameObject((100,100),screen,player)
    yield gameobject
    pygame.quit()

def test_check_collision(game_object):
    """check if there is a collision"""
    game_response = game_object.game_object_collision()
    assert game_response == True, 'The game knows that there is a collision'

def test_check_no_collision(game_object_collision):
    """check if there are no false collision responses"""
    game_response = game_object_collision.game_object_collision()
    assert game_response == False, 'The game knows that there are no false collision responses'
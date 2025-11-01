from classes.npc_classes.easy_npc_racer import EasyNpc
from classes.npc_classes.normal_npc_racer import NormalNpc
import pygame
import pytest

@pytest.fixture
def easy_npc():
    screen = pygame.display.set_mode((100, 100))

    e = EasyNpc((0, 0), screen, 'test racer')
    yield e

@pytest.fixture
def normal_npc():
    screen = pygame.display.set_mode((100, 100))
    n = NormalNpc((0, 0), screen, 'test racer')
    yield n

def test_normal_npc_brain(normal_npc):
    mock_game_object_list = [
        (200, 0, 50, 50),
        (200, 50, 50, 50)
    ]
    mock_vision = 200
    path = normal_npc.draw_row_vision_squares(mock_vision, mock_game_object_list)
    assert path, 'path is set'

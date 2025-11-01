from classes.npc_classes.normal_npc_racer import NormalNpc
import pygame
import pytest

@pytest.fixture
def normal_npc():
    screen = pygame.display.set_mode((200, 200))
    n = NormalNpc((0, 100), screen, 'test racer')
    yield n

def test_normal_npc_find_path(normal_npc):
    mock_game_object_list = [
        (200, 0, 50, 50),
        (200, 50, 50, 50)
    ]
    mock_vision = 200
    path = normal_npc.draw_row_vision_squares(mock_vision, mock_game_object_list)
    assert path, 'path is set'

def test_move_according_current_position_up(normal_npc):
    mock_game_object_list = [
        (200, 50, 50, 50),
        (200, 100, 50, 50),
        (200, 150, 50, 50),
    ]
    mock_vision = 200
    path = normal_npc.draw_row_vision_squares(mock_vision, mock_game_object_list)
    normal_npc.move_according_current_position(path)
    assert normal_npc.velocity[1] < 0 , "viable path is above the npc"


def test_move_according_current_position_down(normal_npc):
    mock_game_object_list = [
        (200, 0, 50, 50),
        (200, 50, 50, 50),
        (200, 100, 50, 50),
    ]
    mock_vision = 200
    path = normal_npc.draw_row_vision_squares(mock_vision, mock_game_object_list)
    normal_npc.move_according_current_position(path)
    assert normal_npc.velocity[1] > 0, "viable path is above the npc"


def test_move_according_current_position(normal_npc):
    mock_game_object_list = [
        (200, 0, 50, 50),
        (200, 50, 50, 50),
        (200, 150, 50, 50),
        (200, 200, 50, 50),
    ]
    mock_vision = 200
    path = normal_npc.draw_row_vision_squares(mock_vision, mock_game_object_list)
    normal_npc.move_according_current_position(path)
    assert normal_npc.velocity[1] == 0, "viable path is in front of the npc"

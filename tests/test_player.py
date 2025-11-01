from classes.player import Player
import pygame
import pytest

@pytest.fixture
def player():
    screen = pygame.display.set_mode((100, 100))
    p = Player((0, 0), screen)
    yield p

class MockKeys(dict):
    def __getitem__(self, key):
        # Return False if key not pressed
        return self.get(key, False)

def test_player_right_movement(player):
    # Simulate pressed keys as a dict
    keys1 = {
        pygame.K_d: True
    }

    mock_keys = MockKeys(keys1)
    player.handle_input(mock_keys)

    keys = {
        pygame.K_RIGHT: True
    }

    mock_keys = MockKeys(keys)
    player.handle_input(mock_keys)
    expected_velocity = player.acceleration
    assert player.velocity[0] == expected_velocity*2, "Player moves right correctly with both key inputs"


def test_player_up_movement(player):
    keys = {
        pygame.K_w: True
    }

    mock_keys = MockKeys(keys)
    player.handle_input(mock_keys)

    keys = {
        pygame.K_UP: True
    }

    mock_keys = MockKeys(keys)
    player.handle_input(mock_keys)

    expected_velocity = -player.vertical_acceleration
    assert player.velocity[1] == expected_velocity * 2, "Player moves up correctly with both key inputs"


def test_player_down_movement(player):
    keys = {
        pygame.K_s: True
    }

    mock_keys = MockKeys(keys)
    player.handle_input(mock_keys)

    keys = {
        pygame.K_DOWN: True
    }

    mock_keys = MockKeys(keys)
    player.handle_input(mock_keys)

    expected_velocity = player.vertical_acceleration
    assert player.velocity[1] == expected_velocity * 2, "Player moves down correctly with both key inputs"

def test_player_idle(player):
    keys = {
    }
    mock_keys = MockKeys(keys)
    player.handle_input(mock_keys)
    assert player.velocity[0] == 0 and player.velocity[1] == 0, "Player velocity should be 0 to be idle"

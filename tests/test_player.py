import pygame
from classes.player import Player

def test_player_position():
    pygame.init()
    screen = pygame.display.set_mode((100, 100))
    player = Player((100, 0), screen)
    assert player.rect.x == 100
    pygame.quit()

def test_right_movement():
    pygame.init()
    screen = pygame.display.set_mode((100, 100))
    player = Player((0, 0), screen)
    player.move_right()
    player.update()
    assert player.velocity[0] > 0
    pygame.quit()



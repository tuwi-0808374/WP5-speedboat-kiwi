from classes.racer import Racer
import pygame
import pytest
import math

@pytest.fixture
def racer():
    pygame.init()
    screen = pygame.display.set_mode((100, 100))
    r = Racer((0, 0), screen)
    yield r
    pygame.quit()

# this test checks if the racers current position is higher
def test_move_right_acceleration(racer):

    for x in range(3):
        racer.move_right()
        racer.update()

    assert racer.velocity[0] == (racer.acceleration * 3), "Racer accelerates at correct speed."

def test_move_right_max_speed(racer):
    for x in range(500):
        racer.move_right()

    assert racer.velocity[0] <= racer.max_speed, "velocity doesnt go above max speed"


def test_move_up(racer):
    # this condition means the racer is moving up
    racer.velocity = [0, 0]
    for x in range(3):
        racer.move_up()
    assert racer.velocity[1] < 0 , "racers velocity should be less then 0"

def test_move_down(racer):
    # this condition means the racer is moving down
    racer.velocity = [0, 0]
    for x in range(3):
        racer.move_down()
        assert racer.velocity[1] > 0, "racers velocity should be greater than 0"

def test_collision_response(racer):
    racer.velocity[0] = 18
    racer.collision_response()
    assert racer.velocity[0] == 10, "forward velocity is halved and rounded to closest number thats able to be devided by 5"
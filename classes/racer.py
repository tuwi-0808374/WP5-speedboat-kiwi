import pygame
import constants

class Racer(pygame.sprite.Sprite):
    def __init__(self, position, screen):
        super().__init__()
        self.image = pygame.Surface((50, 50))
        self.rect = self.image.get_rect()
        self.rect.topleft = position
        self.screen = screen
        self.velocity = [0, 0]
        self.max_speed = 20
        self.acceleration = 0.2
        self.vertical_acceleration = 1
        self.name = "Racer"
        self.sprite_width = 50
        self.sprite_height = 50
        self.position_x = position[0]
        self.position_y = position[1]
        self.finished = False
        self.finished_time = 0.0

    def move_right(self):
        if self.velocity[0] < self.max_speed and (self.velocity[0] + self.acceleration) < self.max_speed:
            self.velocity[0] += self.acceleration
        elif self.velocity != self.max_speed:
            max_acceleration = self.max_speed - self.velocity[0]
            self.velocity[0] += max_acceleration

    def move_up(self):
        if self.velocity[1] < 0:
            self.velocity[1] = 0
        self.velocity[1] += 10

    def move_down(self):
        if self.velocity[1] > 0:
            self.velocity[1] = 0
        self.velocity[1] -= 10

    # if a racer htis an object there forward velocity gets halved
    def collision_response(self):
        new_velocity = self.velocity[0] / 2
        # rounds the new velocity to the closest number devisable by 5
        self.velocity[0] = 5 * round(new_velocity/ 5)

    def update(self):
        self.rect.x += self.velocity[0]
        self.rect.y = max(0, min(self.rect.y, constants.SCREEN_HEIGHT - 30))

    def draw(self, render_pos):
        pass

    def reached_finish(self, finished_time):
        if not self.finished:
            self.finished = True
            self.finished_time = finished_time
            print(f"{self.name} has reached the finish in {finished_time} seconds.")
            return True
        return False
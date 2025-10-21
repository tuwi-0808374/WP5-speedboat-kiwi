import os

import pygame
import constants
from classes.sprite import Sprite_loader
import random
class Racer(pygame.sprite.Sprite):
    def __init__(self, position, screen):
        super().__init__()
        self.image = pygame.Surface((100, 50))
        self.rect = self.image.get_rect()
        self.rect.topleft = position
        self.screen = screen
        self.velocity = [0, 0]
        self.max_speed = 14
        self.max_vertical_speed = 8
        self.acceleration = 0.2
        self.vertical_acceleration = 0.8
        self.name = "Racer"
        self.sprite_width = 100
        self.sprite_height = 50
        self.position_x = position[0]
        self.position_y = position[1]
        self.finished = False
        self.finished_time = 0.0
        self.idle_sprite_frames = []
        self.sprite_frames = []
        self.cool_down = 100
        self.idle_cool_down = 1000
        self.last_updated_time = pygame.time.get_ticks()
        self.initial_render()
        self.idle_frame_index = 0
        self.movement_frame_index = 0

    # the initial render sets the sprites for each animation loop and puts it in a list.
    def initial_render(self):
        sprite_loader = Sprite_loader()
        # for now i made it that every boat has a random color but later this we can add a feature to use your own color
        color_tuple = (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))
        # set location of the sprite sheet for the animation loop
        source_file_dir = os.path.dirname(os.path.abspath(__file__))
        sprite_sheet_image = pygame.image.load(os.path.join(source_file_dir, '../assets/sprites/Boat idle.png'))
        # sets the coordinates for each frames
        self.idle_sprite_frames.append(sprite_loader.get_sprite_frame(sprite_sheet_image, (30, 62), (0, 0), 1.6129,color_tuple))
        self.idle_sprite_frames.append(sprite_loader.get_sprite_frame(sprite_sheet_image, (30, 62), (-64, 0), 1.6129,color_tuple))

        sprite_sheet_image = pygame.image.load(os.path.join(source_file_dir, '../assets/sprites/Boat moving.png'))
        self.sprite_frames.append(sprite_loader.get_sprite_frame(sprite_sheet_image, (30, 62), (-64, 0), 1.6129, color_tuple))
        self.sprite_frames.append(sprite_loader.get_sprite_frame(sprite_sheet_image, (30, 62), (-128, 0), 1.6129,color_tuple))
        self.sprite_frames.append(sprite_loader.get_sprite_frame(sprite_sheet_image, (30, 62), (0, -64), 1.6129,color_tuple))
        self.sprite_frames.append(sprite_loader.get_sprite_frame(sprite_sheet_image, (30, 62), (-64, -64), 1.6129,color_tuple))

    def move_right(self):
        # check if velocity or if you add accelaration to velocity it isnt bigger than max speed. if so add acceleration to velocity
        if self.velocity[0] < self.max_speed and (self.velocity[0] + self.acceleration) < self.max_speed:
            self.velocity[0] += self.acceleration
        # check if velocity isnt max speed if so add the max possible acceleration to velocity to not go over max speed
        elif self.velocity != self.max_speed:
            max_acceleration = self.max_speed - self.velocity[0]
            self.velocity[0] += max_acceleration

    def move_up(self):
        if self.velocity[1] > -self.max_vertical_speed and (self.velocity[1] - self.vertical_acceleration) > -self.max_vertical_speed:
            self.velocity[1] -= self.vertical_acceleration
        elif self.velocity[1] != -self.max_vertical_speed:
            max_acceleration = -self.max_vertical_speed - self.velocity[1]
            self.velocity[1] -= max_acceleration

    def move_down(self):
        if self.velocity[1] < self.max_vertical_speed and (self.velocity[1] + self.vertical_acceleration) < self.max_vertical_speed:
            self.velocity[1] += self.vertical_acceleration
        elif self.velocity[1] != self.max_vertical_speed:
            max_acceleration = -self.max_vertical_speed + self.velocity[1]
            self.velocity[1] -= max_acceleration

    # if a racer this an object there forward velocity gets halved
    def collision_response(self):
        if self.velocity[0] >= 3:
            new_velocity = self.velocity[0] / 2
            # rounds the new velocity to the closest number devisable by 5
            self.velocity[0] = 5 * round(new_velocity/ 5)

    # update the racers rectangle with the velocity while check if it stays on the screen then draw it
    def update(self):
        self.rect.x += self.velocity[0]
        self.rect.y += self.velocity[1]
        self.rect.y = max(0, min(self.rect.y, constants.SCREEN_HEIGHT - 50))
        self.draw((self.rect.x, self.rect.y))

    # draw the sprite of the race over the rectangle
    def draw(self, render_pos):
        # if racer is not moving forward use the idle sprite
        if self.velocity[0]==0:
            current_time = pygame.time.get_ticks()
            if current_time - self.last_updated_time >= self.idle_cool_down:
                self.last_updated_time = current_time
                self.idle_frame_index += 1
            self.screen.blit(self.idle_sprite_frames[self.idle_frame_index%2].convert_alpha(), render_pos)
        # if the racer is moving use the movement sprite
        elif self.velocity[0]!=0:
            current_time = pygame.time.get_ticks()
            if current_time - self.last_updated_time >= self.cool_down:
                self.last_updated_time = current_time
                self.movement_frame_index += 1
            if self.movement_frame_index >= len(self.sprite_frames):
                self.movement_frame_index = 0
            self.screen.blit(self.sprite_frames[self.movement_frame_index].convert_alpha(), render_pos)

    # if the finish is reached it will set the finished time
    def reached_finish(self, finished_time):
        if not self.finished:
            self.finished = True
            self.finished_time = finished_time
            return True
        return False
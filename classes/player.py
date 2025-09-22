from classes.racer import Racer
import pygame

class Player(Racer):
    def __init__(self, position, screen):
        super().__init__(position, screen)
        self.name = "Player"

    def handle_input(self, keys):
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.velocity[0] = min(self.velocity[0] + self.acceleration, self.max_speed)
        else:
            self.velocity[0] = max(self.velocity[0] - self.acceleration, 0)
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            self.rect.y -= 5
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            self.rect.y += 5
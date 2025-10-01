from classes.racer import Racer
import pygame

class Player(Racer):
    def __init__(self, position, screen):
        super().__init__(position, screen)
        self.name = "Player"
        self.image.fill((255, 0, 255))
        self.vertical_speed = 5

    def handle_input(self, keys: pygame.key) -> None:
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.move_right()
        else:
            self.velocity[0] = max(self.velocity[0] - self.acceleration, 0)
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            self.rect.y -= self.vertical_speed
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            self.rect.y += self.vertical_speed

    def move_right(self):
        self.velocity[0] = min(self.velocity[0] + self.acceleration, self.max_speed)



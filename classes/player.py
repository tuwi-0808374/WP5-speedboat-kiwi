from classes.racer import Racer
import pygame

class Player(Racer):
    def __init__(self, position, screen):
        super().__init__(position, screen)
        self.name = "Player"
        self.image.fill((255, 0, 255))

    def handle_input(self, keys: pygame.key) -> None:

        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.move_right()
        else:
            self.velocity[0] = max(self.velocity[0] - self.acceleration, 0)

        if keys[pygame.K_UP] or keys[pygame.K_w]:
            self.move_up()

        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            self.move_down()

        if not keys[pygame.K_UP] and not keys[pygame.K_w] and not keys[pygame.K_DOWN] and not keys[pygame.K_s]:

            if self.velocity[1] < 0:
                self.velocity[1] = max(self.velocity[1] - self.acceleration*2, 0)
            elif self.velocity[1] > 0:
                self.velocity[1] = max(self.velocity[1] - self.acceleration*2, 0)
import pygame
from constants import *
from classes.player import Player
from classes.background import Background

class GameManager:
    def __init__(self):
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        self.player = Player((100, SCREEN_HEIGHT / 2), self.screen)
        self.background = Background(self.screen)
        self.running = True
        self.game_state = 0
        self.clock = pygame.time.Clock()
        self.all_sprites = pygame.sprite.Group()
        self.all_sprites.add(self.player)

    def handle_input(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
        keys = pygame.key.get_pressed()
        self.player.handle_input(keys)

    def update(self):
        self.all_sprites.update()

    def render(self):
        self.screen.fill((0, 128, 255))
        self.background.draw(self.player.rect.x)
        render_x = self.player.rect.x - (self.player.rect.x - SCREEN_WIDTH / 4)
        render_pos = (render_x, self.player.rect.y)
        for sprite in self.all_sprites:
            self.screen.blit(sprite.image, render_pos)
        pygame.display.flip()

    def run(self):
        while self.running:
            self.handle_input()
            self.update()
            self.render()
            self.clock.tick(FPS)
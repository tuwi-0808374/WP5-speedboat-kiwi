import pygame

from classes.rock import Rock
from constants import *
from classes.player import Player
from classes.npc_racer import Npc
from classes.background import Background

class GameManager:
    def __init__(self):

        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        self.player = Player((100, SCREEN_HEIGHT / 2), self.screen)

        self.set_difficulty = "easy"
        self.npc_racers = pygame.sprite.Group()

        self.npc = Npc((100, 30), self.screen, 'npc1', self.set_difficulty)
        self.npc_racers.add(self.npc)
        self.npc = Npc((100, 180), self.screen, 'npc2', self.set_difficulty)
        self.npc_racers.add(self.npc)
        self.npc = Npc((100, 390), self.screen, 'npc3', self.set_difficulty)
        self.npc_racers.add(self.npc)
        self.npc = Npc((100, 530), self.screen, 'npc4', self.set_difficulty)
        self.npc_racers.add(self.npc)

        self.background = Background(self.screen)
        self.running = True
        self.game_state = 0
        self.clock = pygame.time.Clock()


        self.game_objects = pygame.sprite.Group()

        self.rock = Rock((400, 30), self.screen)
        self.game_objects.add(self.rock)
        self.rock = Rock((800, 50), self.screen)
        self.game_objects.add(self.rock)
        self.rock = Rock((400, 400), self.screen)
        self.game_objects.add(self.rock)
        self.rock = Rock((700, 100), self.screen)
        self.game_objects.add(self.rock)

    def handle_input(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
                self.running = False
        keys = pygame.key.get_pressed()
        self.player.handle_input(keys)

    def update(self):
        self.player.update()
        self.game_objects.update()
        self.npc_racers.update()

        for sprite in self.game_objects:
            if self.player.rect.colliderect(sprite.rect):
                print("Game Over")

    def render(self):
        pygame.font.init()
        my_font = pygame.font.SysFont("Arial",30)
        self.screen.fill((0, 128, 255))
        render_pos = (self.player.rect.x, self.player.rect.y)
        self.background.draw(self.player.rect.x)
        offset_x = 100

        adjusted_x = self.player.rect.x - (render_pos[0] - offset_x)
        self.screen.blit(self.player.image, (adjusted_x, self.player.rect.y))

        for npc in self.npc_racers:
            adjusted_x = npc.rect.x - (self.player.rect.x - 100)
            text_surface = my_font.render(f"{npc.name}", False, (0, 0, 0))
            npc.draw_vision_square(adjusted_x)
            self.screen.blit(npc.image, (adjusted_x, npc.rect.y))
            self.screen.blit(text_surface, (adjusted_x, npc.rect.y))

        for sprite in self.game_objects:
            adjusted_x = sprite.rect.x - (self.player.rect.x - 100)
            self.screen.blit(sprite.image, (adjusted_x, sprite.rect.y))

        pygame.display.flip()

    def run(self):
        while self.running:
            self.handle_input()
            self.update()
            self.render()
            self.clock.tick(FPS)
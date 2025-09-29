import pygame

from classes.rock import Rock
from constants import *
from classes.player import Player
from classes.background import Background
from classes.level_manager import LevelManager
from classes.level_block import LevelBlock
from classes.rock import Rock

class GameManager:
    def __init__(self):
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        self.player = Player((100, SCREEN_HEIGHT / 2), self.screen)
        self.background = Background(self.screen)
        self.running = True
        self.game_state = 0
        self.clock = pygame.time.Clock()

        self.game_objects = pygame.sprite.Group()

        # self.rock = Rock((400, 30), self.screen)
        # self.game_objects.add(self.rock)
        # self.rock = Rock((800, 50), self.screen)
        # self.game_objects.add(self.rock)
        # self.rock = Rock((400, 400), self.screen)
        # self.game_objects.add(self.rock)
        # self.rock = Rock((700, 100), self.screen)
        # self.game_objects.add(self.rock)

        self.level_manager = LevelManager()
        race_way = self.level_manager.generate_race_way(10, difficulty=Difficulty.EASY)
        for block_index, block in enumerate(race_way):
            for x in range(len(block.layout)):
                for y in range(len(block.layout[0])):
                    if block.layout[x][y] == 1:
                        rock = Rock((block_index * len(block.layout[0]) * TILE_SIZE + y * TILE_SIZE, x * TILE_SIZE),
                                    self.screen)
                        self.game_objects.add(rock)


    def handle_input(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
                self.running = False
        keys = pygame.key.get_pressed()
        self.player.handle_input(keys)

    def update(self):
        self.player.update()
        self.game_objects.update()

        for sprite in self.game_objects:
            if self.player.rect.colliderect(sprite.rect):
                print("Game Over")

    def render(self):
        self.screen.fill((0, 128, 255))
        render_pos = (self.player.rect.x, self.player.rect.y)
        self.background.draw(self.player.rect.x)
        offset_x = 100
        adjusted_x = self.player.rect.x - (render_pos[0] - offset_x)
        self.screen.blit(self.player.image, (adjusted_x, self.player.rect.y))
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
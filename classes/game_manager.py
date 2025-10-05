import pygame

from classes.rock import Rock
from constants import *
from classes.player import Player
from classes.npc_racer import Npc
from classes.background import Background
from classes.level_manager import LevelManager
from classes.level_block import LevelBlock
from classes.rock import Rock
from classes.finish import Finish

class GameManager:
    def __init__(self):

        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

        self.set_difficulty = "easy"
        self.npc_racers = pygame.sprite.Group()

        self.background = Background(self.screen)
        self.running = True
        self.game_state = 0
        self.clock = pygame.time.Clock()

        self.game_objects = pygame.sprite.Group()
        self.finish_objects = pygame.sprite.Group()

        self.level_manager = LevelManager()

        race_way = self.level_manager.generate_race_way(10, difficulty=Difficulty.EASY)
        for block_index, block in enumerate(race_way):
            # start block, player and npc starting positions
            if block_index == 0:
                for x in range(len(block.layout)):
                    for y in range(len(block.layout[0])):
                        position = (block_index * len(block.layout[0]) * TILE_SIZE + y * TILE_SIZE, x * TILE_SIZE)
                        if block.layout[x][y] == 1:
                            self.player = Player(position, self.screen)
                        if block.layout[x][y] > 1:
                            self.npc = Npc(position, self.screen, f'npc{block_index + 1}', self.set_difficulty)
                            self.npc_racers.add(self.npc)

            # end block, finish line
            elif block_index == len(race_way) - 1:
                for x in range(len(block.layout)):
                    for y in range(len(block.layout[0])):
                        if block.layout[x][y] == 10:
                            position = (block_index * len(block.layout[0]) * TILE_SIZE + y * TILE_SIZE, x * TILE_SIZE)
                            finish = Finish(position, self.screen)
                            self.finish_objects.add(finish)
                            self.game_objects.add(finish)

            # the middle of the raceway
            else:
                for x in range(len(block.layout)):
                    for y in range(len(block.layout[0])):
                        if block.layout[x][y] == 1:
                            position = (block_index * len(block.layout[0]) * TILE_SIZE + y * TILE_SIZE, x * TILE_SIZE)
                            rock = Rock(position, self.screen)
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
        for npc in self.npc_racers:
            npc.brain()
        self.npc_racers.update()


        for sprite in self.game_objects:
            if self.player.rect.colliderect(sprite.rect):
                for npc in self.npc_racers:
                    npc.brain()

        # Check if any racer collides with the finish line
        for finish in self.finish_objects:
            # Player
            if finish.rect.colliderect(self.player.rect):
                self.player.reached_finish()

            # Other racers
            collided_npcs = pygame.sprite.spritecollide(finish, self.npc_racers, False)
            for npc in collided_npcs:
                npc.reached_finish()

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

    # return the current time of the current race
    def get_current_race_time(self):
        pass
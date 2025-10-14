import random
import pygame

from classes.particle_system import ParticleSystem
from classes.state_manager import StateManager
from constants import *
from classes.player import Player
from classes.npc_racer import Npc
from classes.background import Background
from classes.level_manager import LevelManager
from classes.rock import Rock
from classes.finish import Finish
from classes.ui import UI
from classes.enums import *

class GameManager:
    def __init__(self):
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        self.ui = UI(self)
        self.set_difficulty = Difficulty.HARD
        self.running = True
        self.game_state = StateManager()
        self.setup()
        self.background = Background(self.screen)
        self.clock = pygame.time.Clock()
        self.start_time = pygame.time.get_ticks()
        self.level_manager = LevelManager()
        self.create_race_way()
        self.particle_system = ParticleSystem()

    def setup(self):
        self.npc_racers = pygame.sprite.Group()
        self.all_racers = pygame.sprite.Group()
        self.game_state.set_state(GameState.GAME_PLAY)
        self.start_time = pygame.time.get_ticks()
        self.game_objects = pygame.sprite.Group()
        self.game_object_list = []
        self.finish_objects = pygame.sprite.Group()
        self.level_manager = LevelManager()


    def restart_race(self):
        self.setup()
        self.create_race_way()

    def create_race_way(self):
        race_way = self.level_manager.generate_race_way(10, difficulty=self.set_difficulty)
        for block_index, block in enumerate(race_way):
            for x in range(len(block.layout)):
                for y in range(len(block.layout[0])):
                    position = (block_index * len(block.layout[0]) * TILE_SIZE + y * TILE_SIZE, x * TILE_SIZE)
                    # start positions
                    if block_index == 0:
                        if block.layout[x][y] == 1:
                            self.player = Player(position, self.screen)
                            self.all_racers.add(self.player)
                        if block.layout[x][y] > 1:
                            self.npc = Npc(position, self.screen, f'npc{block.layout[x][y]}', self.set_difficulty)
                            # giving different speed to test the finsih time
                            self.npc.max_speed = random.randint( 10, 20 )
                            self.npc.set_difficulty()
                            self.npc_racers.add(self.npc)
                            self.all_racers.add(self.npc)
                    # finish line
                    elif block_index == len(race_way) - 1:
                        if block.layout[x][y] == 10:
                            finish = Finish(position, self.screen)
                            self.finish_objects.add(finish)
                            self.game_objects.add(finish)
                    # middle part raceway
                    else:
                        if block.layout[x][y] == 1:
                            rock = Rock(position, self.screen)
                            self.game_objects.add(rock)
                            self.game_object_list.append(rock.rect)

    def handle_input(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
                self.running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    self.restart_race()
        keys = pygame.key.get_pressed()
        self.player.handle_input(keys)

    def update(self):
        # GAMEPLAY STATE
        if self.game_state.get_state() == GameState.GAME_PLAY or self.game_state.get_state() == GameState.PLAYER_FINISHED:
            self.player.update()

            if self.player.velocity[0] > 0:
                particle_y = self.player.rect.y + self.player.sprite_height / 2
                particle_x = self.player.rect.x
                self.particle_system.add_particle(particle_x, particle_y, 10)

            self.game_objects.update()
            for npc in self.npc_racers:
                if self.npc.velocity[0] > 0:
                    particle_y = npc.rect.y + npc.sprite_height / 2
                    particle_x = npc.rect.x
                    self.particle_system.add_particle(particle_x, particle_y, 10)

                npc.draw_vision_square(npc.rect.x, npc.rect.y)
                npc.brain(self.screen.get_height(), self.game_object_list)
            self.npc_racers.update()

            # Check if any racer collides with the finish line
            for finish in self.finish_objects:
                finished_time =(pygame.time.get_ticks()-self.start_time)/1000
                # Player
                if finish.rect.colliderect(self.player.rect):
                    self.player.reached_finish(finished_time)

                # Other racers
                collided_npcs = pygame.sprite.spritecollide(finish, self.npc_racers, False)
                for npc in collided_npcs:
                    npc.reached_finish(finished_time)


            self.particle_system.update()


            if self.player.finished_time > 0:
                self.game_state.set_state(GameState.PLAYER_FINISHED)

        # MAIN MENU STATE
        elif self.game_state.get_state() == GameState.MAIN_MENU:
            # hier de logica voor de main menu
            pass

    def all_racers_finished(self):
        if not self.player.finished:
            return False
        for npc in self.npc_racers:
            if not npc.finished:
                return False
        return True

    def get_player_rank(self):
        sorted_by_x_position_racers = sorted(self.all_racers, key=lambda x: x.rect.x, reverse=True)
        for index, racer in enumerate(sorted_by_x_position_racers):
            if isinstance(racer, Player):
                return index + 1
        return -1

    def render(self):
        pygame.font.init()
        self.screen.fill((0, 128, 255))
        render_pos = (self.player.rect.x, self.player.rect.y)
        self.background.draw(self.player.rect.x)

        self.particle_system.draw(self.screen, self.player.rect.x - 100)

        offset_x = 100
        adjusted_x = self.player.rect.x - (render_pos[0] - offset_x)
        self.player.draw((adjusted_x, self.player.rect.y))

        for npc in self.npc_racers:
            adjusted_x = npc.rect.x - (self.player.rect.x - 100)
            npc.draw((adjusted_x, npc.rect.y))
            npc.draw_vision_square(adjusted_x, npc.rect.y)

        for sprite in self.game_objects:
            adjusted_x = sprite.rect.x - (self.player.rect.x - 100)
            self.screen.blit(sprite.image, (adjusted_x, sprite.rect.y))

        self.ui.render()

        pygame.display.flip()

    def run(self):
        while self.running:
            self.handle_input()
            self.update()
            self.render()
            self.clock.tick(FPS)
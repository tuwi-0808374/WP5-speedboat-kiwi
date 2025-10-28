import pygame

from classes.enums import GameState
from constants import *


class UI:
    def __init__(self, game_manager):
        self.game_manager = game_manager
        pygame.font.init()
        self.my_font = pygame.font.SysFont('Arial', 30)
        pass

    def render(self):
        state = self.game_manager.game_state.get_state()


        if state == GameState.COUNT_DOWN:
            self.show_count_down()

        if state == GameState.MAIN_MENU:
            pass

        if state == GameState.GAME_PLAY:
            self.render_rank()
            self.show_current_time()

        if state == GameState.PLAYER_FINISHED:
            self.show_best_time()


    def show_current_time(self):
        time_in_seconds = (pygame.time.get_ticks()-self.game_manager.start_time)/1000
        text_surface = self.my_font.render(f"{time_in_seconds}", False, (0, 0, 0))
        self.game_manager.screen.blit(text_surface, (SCREEN_WIDTH - 50, 0))


    def render_rank(self):
        text_surface = self.my_font.render(f"Rank: {self.game_manager.get_player_rank()}", False, (0, 0, 0))
        self.game_manager.screen.blit(text_surface, (0, 0))
        pass

    def show_best_time(self):
        text_surface = self.my_font.render(f"RACE FINISHED", False, (0, 0, 0))
        self.game_manager.screen.blit(text_surface, (SCREEN_WIDTH / 2 - 100, SCREEN_HEIGHT / 3 - 100))

        sorted_racers = sorted(self.game_manager.all_racers, key=lambda x: x.finished_time, reverse=False)
        # print("Here are the results...:")
        offset_y = 0
        for racer in sorted_racers:
            if racer.finished_time > 0:
                # print(f"racer: {racer.name} time: {racer.finished_time}")

                text_surface = self.my_font.render(f"racer: {racer.name} time: {racer.finished_time}", False, (0, 0, 0))
                self.game_manager.screen.blit(text_surface, (SCREEN_WIDTH/2 - 100, SCREEN_HEIGHT/3 + offset_y))
                offset_y += 30

    def show_count_down(self):
        time_in_seconds = (pygame.time.get_ticks() - self.game_manager.start_time) / 1000
        time_in_seconds = self.game_manager.count_down - time_in_seconds
        if time_in_seconds <= 1:
            time_in_seconds = "GO!"
        else:
            time_in_seconds = int(time_in_seconds)
        text_surface = self.my_font.render(f"{time_in_seconds}", False, (0, 0, 0))
        self.game_manager.screen.blit(text_surface, (SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 - 100))
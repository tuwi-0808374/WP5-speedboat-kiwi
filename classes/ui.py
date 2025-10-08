import pygame

from classes.enums import GameState
from constants import *


class UI():
    def __init__(self, game_manager):
        self.game_manager = game_manager
        pygame.font.init()
        self.my_font = pygame.font.SysFont('Arial', 30)
        pass

    def render(self):
        state = self.game_manager.game_state.get_state()

        if state == GameState.MAIN_MENU:
            pass

        if state == GameState.GAME_PLAY:
            self.render_rank()

        if state == GameState.GAME_OVER:
            text_surface = self.my_font.render(f"RACE FINISHED", False, (0, 0, 0))
            self.game_manager.screen.blit(text_surface, (SCREEN_WIDTH/2 - 100, SCREEN_HEIGHT/3 - 100))

            self.show_best_time()



    def render_rank(self):
        text_surface = self.my_font.render(f"Rank: {self.game_manager.get_player_rank()}", False, (0, 0, 0))
        self.game_manager.screen.blit(text_surface, (0, 0))
        pass

    def show_best_time(self):
        sorted_racers = sorted(self.game_manager.all_racers, key=lambda x: x.finished_time, reverse=False)
        print("Here are the results...:")
        offset_y = 0
        for racer in sorted_racers:
            print(f"racer: {racer.name} time: {racer.finished_time}")

            text_surface = self.my_font.render(f"racer: {racer.name} time: {racer.finished_time}", False, (0, 0, 0))
            self.game_manager.screen.blit(text_surface, (SCREEN_WIDTH/2 - 100, SCREEN_HEIGHT/3 + offset_y))
            offset_y += 30

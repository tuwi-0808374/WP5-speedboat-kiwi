import os
import pygame
from constants import *
from classes.enums import GameState

class EndScreen:
    def __init__(self, game):
        self.game = game
        self.screen = game.screen
        self.font = pygame.font.SysFont('None', 80)
        self.small_font = pygame.font.SysFont('None', 40)
        self.selected_option = 0
        self.options = ["Back to Main Menu", "Quit Game"]
        source_file_dir = os.path.dirname(os.path.abspath(__file__))
        self.sprite = pygame.image.load(os.path.join(source_file_dir, '../assets/sprites/water-7434530_640.png'))

    def handle_input(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                self.selected_option = (self.selected_option - 1) % len(self.options)
            elif event.key == pygame.K_DOWN:
                self.selected_option = (self.selected_option + 1) % len(self.options)
            elif event.key == pygame.K_RETURN:
                if self.selected_option == 0:
                    # Terug naar main menu
                    self.game.game_state.set_state(GameState.MAIN_MENU)
                elif self.selected_option == 1:
                    self.game.running = False

    def render(self):
        self.screen.blit(self.sprite, (0, 0))
        title = self.font.render("Race Finished!", True, (0, 0, 255))
        self.screen.blit(title, (SCREEN_WIDTH//2 - title.get_width()//2, 80))

        #toon tijden
        y_offset = 200
        text = self.small_font.render(f"Your time: {self.game.player.finished_time:.2f}s", True, (0, 0, 255))
        self.screen.blit(text, (SCREEN_WIDTH//2 - text.get_width()//2, y_offset))

        for i, npc in enumerate(self.game.npc_racers):
            text = self.small_font.render(f"{npc.name} time: {npc.finished_time:.2f}s", True, (50, 50, 50))
            self.screen.blit(text, (SCREEN_WIDTH//2 - text.get_width()//2, y_offset + (i+1)*40))

        #opties
        for i, option in enumerate(self.options):
            color = (50,50,50) if i != self.selected_option else (0, 0, 255)
            text = self.small_font.render(option, True, color)
            self.screen.blit(text, (SCREEN_WIDTH//2 - text.get_width()//2, 450 + i * 60))
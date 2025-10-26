import pygame
from constants import *
from classes.enums import GameState

class MainMenu:
    def __init__(self, game):
        self.game = game
        self.screen = game.screen
        self.font = pygame.font.SysFont(None, 72)
        self.small_font = pygame.font.SysFont(None, 36)
        self.selected_option = 0
        self.options = ["Start game", "Quit game"]

    def handle_input(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                self.selected_option = (self.selected_option - 1) % len(self.options)
            elif event.key == pygame.K_DOWN:
                self.selected_option = (self.selected_option + 1) % len(self.options)
            elif event.key == pygame.K_RETURN:
                if self.selected_option == 0: #start game
                    self.game.restart_race()
                    self.game.game_state.set_state(GameState.GAME_PLAY)
                elif self.selected_option == 1: #quit
                    self.game.running = False

    def render(self):
        self.screen.fill((0, 0, 50))
        title = self.font.render("Ocean Racer", True, (0, 200, 255))
        self.screen.blit(title, (SCREEN_WIDTH//2 - title.get_width()//2, 100))

        for i, option in enumerate(self.options):
            color = (255, 0, 0) if i != self.selected_option else (255, 200, 0)
            text = self.small_font.render(option, True, color)
            self.screen.blit(text, (SCREEN_WIDTH//2 - text.get_width()//2, 300 + i * 60))
import os
import pygame
from constants import *
from classes.enums import GameState

class MainMenu:
    def __init__(self, game):
        self.game = game
        self.screen = game.screen
        self.font = pygame.font.SysFont(None, 100)
        self.small_font = pygame.font.SysFont(None, 42)

        self.menu_state = "main"
        self.selected_option = 0
        self.options = ["Start game", "Options", "Quit game"]

        self.difficulty_options = ["EASY", "NORMAL", "HARD"]
        self.selected_difficulty = self.difficulty_options.index(self.game.set_difficulty.name)
        self.selected_option_options_menu = 0
        self.options_menu_choices = ["Difficulty", "Back"]

        source_file_dir = os.path.dirname(os.path.abspath(__file__))
        self.sprite = pygame.image.load(os.path.join(source_file_dir, '../assets/sprites/water-7434530_640.png'))

    def handle_input(self, event):
        if event.type == pygame.KEYDOWN:
            if self.menu_state == "main":
                if event.key == pygame.K_UP:
                    self.selected_option = (self.selected_option - 1) % len(self.options)
                elif event.key == pygame.K_DOWN:
                    self.selected_option = (self.selected_option + 1) % len(self.options)
                elif event.key == pygame.K_RETURN:
                    if self.selected_option == 0: #start game
                        self.game.restart_race()
                        self.game.game_state.set_state(GameState.GAME_PLAY)
                    elif self.selected_option == 1: #options
                        self.menu_state = "options"
                    elif self.selected_option == 2: #quit
                        self.game.running = False

            elif self.menu_state == "options":
                if event.key == pygame.K_UP:
                    self.selected_option_options_menu = (self.selected_option_options_menu - 1) % len(self.options_menu_choices)
                elif event.key == pygame.K_DOWN:
                    self.selected_option_options_menu = (self.selected_option_options_menu + 1) % len(self.options_menu_choices)
                elif event.key == pygame.K_LEFT and self.selected_option_options_menu == 0:
                    self.selected_difficulty = (self.selected_difficulty - 1) % len(self.difficulty_options)
                elif event.key == pygame.K_RIGHT and self.selected_option_options_menu == 0:
                    self.selected_difficulty = (self.selected_difficulty + 1) % len(self.difficulty_options)
                elif event.key == pygame.K_RETURN:
                    if self.selected_option_options_menu == 1:
                        difficulty_name = self.difficulty_options[self.selected_difficulty]
                        self.game.set_difficulty = getattr(Difficulty, difficulty_name)
                        self.menu_state = "main"


    def render(self):
        self.screen.blit(self.sprite, (0,0))

        if self.menu_state == "main":
            title = self.font.render("Ocean Racer", True, (255, 209, 26))
            self.screen.blit(title, (SCREEN_WIDTH//2 - title.get_width()//2, 100))

            for i, option in enumerate(self.options):
                color = (50, 50, 50) if i != self.selected_option else (255, 209, 26)
                text = self.small_font.render(option, True, color)
                self.screen.blit(text, (SCREEN_WIDTH//2 - text.get_width()//2, 300 + i * 60))

        elif self.menu_state == "options":
            title = self.font.render("Options", True, (255, 209, 26))
            self.screen.blit(title, (SCREEN_WIDTH//2 - title.get_width()//2, 100))

            for i, option in enumerate(self.options_menu_choices):
                color = (50, 50, 50) if i != self.selected_option_options_menu else (255, 209, 26)
                if option == "Difficulty":
                    difficulty_text = f"{option}: {self.difficulty_options[self.selected_difficulty]}"
                    text = self.small_font.render(difficulty_text, True, color)
                else:
                    text = self.small_font.render(option, True, color)

                self.screen.blit(text, (SCREEN_WIDTH//2 - text.get_width()//2, 300 + i * 60))
import pygame



class UI():
    def __init__(self, game_manager):
        self.game_manager = game_manager
        pygame.font.init()
        self.my_font = pygame.font.SysFont('Arial', 30)
        pass

    def render(self):

        if self.game_manager.game_state.get_state() == 0:
            self.render_rank()
        pass

    def render_rank(self):
        text_surface = self.my_font.render(f"Rank: {self.game_manager.get_player_rank()}", False, (0, 0, 0))
        self.game_manager.screen.blit(text_surface, (0, 0))
        pass
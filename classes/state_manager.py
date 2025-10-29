from classes.enums import GameState

class StateManager:
    def __init__(self):
        self.game_state = GameState.MAIN_MENU
        pass

    def set_state(self, game_state: GameState):
        self.game_state = game_state
        pass

    def get_state(self):
        return self.game_state
        pass

    def set_settings(self):
        pass

    def get_settings(self):
        pass

    def pause_game(self):
        pass

    def resume_game(self):
        pass

    def quit_game(self):
        pass

    def restart_game(self):
        pass

    def start_game(self):
        pass

    def get_race_time(self):
        pass
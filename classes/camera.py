import constants

class Camera:
    def __init__(self):
        self.offset_x = 0

    def update(self, player_position_x):
        self.offset_x = player_position_x - constants.SCREEN_WIDTH // 4
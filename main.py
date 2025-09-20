import pygame
from classes.game_manager import GameManager

def main():
    pygame.init()
    game = GameManager()
    game.run()
    pygame.quit()

if __name__ == "__main__":
    main()
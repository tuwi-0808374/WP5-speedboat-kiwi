import pygame
class Sprite_loader:
    def get_sprite_frame(self, sprite_sheet, proportions,dest, scale):
        image = pygame.Surface(proportions).convert_alpha()
        image.blit(sprite_sheet, dest)
        image = pygame.transform.scale(image, (proportions[0] * scale, proportions[1] * scale))
        image = pygame.transform.rotate(image, -90)
        image.set_colorkey((254, 71, 15))
        return image
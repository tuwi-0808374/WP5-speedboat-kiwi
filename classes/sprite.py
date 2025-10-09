from turtledemo.paint import changecolor

import pygame
class Sprite_loader:
    def get_sprite_frame(self, sprite_sheet, proportions,dest, scale, change):
        image = pygame.Surface(proportions).convert_alpha()
        image.blit(sprite_sheet, dest)
        image = pygame.transform.scale(image, (proportions[0] * scale, proportions[1] * scale))
        image = pygame.transform.rotate(image, -90)
        image.set_colorkey((254, 71, 15))



        if change:
            return self.change_boat_wrap(image,change)
        else:
            return image
    def change_boat_wrap(self,image,change):
        image.lock()
        width, height = image.get_size()
        change_color = (
            max(int(change[0]) - 80, 60),
            max(int(change[1]) - 80, 60),
            max(int(change[2]) - 80, 60)
        )
        change_color_light = (
                            min(int(change[0])+120,255),
                            min(int(change[1])+120,255),
                            min(int(change[2])+120,255)
        )

        change_color_dark =(
                            max(int(change[0])-120,0),
                            max(int(change[1])-120,0),
                            max(int(change[2])-120,0),
        )
        colors=[
            {
                "target":(92,171,94),
                "color": change_color
            },
            {
                "target": (154, 226, 155),
                "color": change_color_light
            },
            {
                "target": (109,84,18),
                "color": change_color_dark
            },
            ]
        print(colors)
        for x in range(width):
            for y in range(height):
                for color in colors:
                    if image.get_at((x, y))[:3] == color['target']:
                        image.set_at((x, y), color['color'])


        image.unlock()

        return image
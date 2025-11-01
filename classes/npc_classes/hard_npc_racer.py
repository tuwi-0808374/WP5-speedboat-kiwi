from classes.npc_classes.smart_npc_racer import SmartNpc
import pygame

class HardNpc(SmartNpc):
    def __init__(self, position, screen, name):
        super().__init__(position, screen,name)
        self.path = []
        self.hit_chance = 5
        self.screen_height = screen.get_height()
        self.ray_points = int(self.screen_height / 50)
        self.vision_square = pygame.Rect
        self.vision_square_list = []
        self.current_target = [self.rect.x, self.rect.y]


    # draws square that detects if a rock is infront of the boat
    def draw_vision_square(self, x, y):
        self.vision_square = pygame.Rect((int(x)+250, int(y)), (50, 50))
        # pygame.draw.rect(self.screen, (255, 0, 0), self.vision_square)

    #creates row of vision squares across y-axis that give back if a possible path
    def draw_row_vision_squares(self,vision_x,game_object_list):
        vision_square_list = []
        # creates for every 50 pixels down a vision square
        for i in range(self.ray_points):
            vision_square_list.append(pygame.Rect((int(vision_x), int(self.screen_height/self.ray_points*  i)), (50,50)))

        possible_path = []
        # checks the entire row and then gives back a possible path with coordinates
        for s in vision_square_list:
            if s.collidelist(game_object_list) < 0:
                possible_path.append(s)
        return possible_path


    def brain(self,game_object_list):
        # npcs will always move right
        self.move_right()
        # checks if the main vision square hits a rock then draws a row
        if (self.rect.y < self.screen_height / 4) and (self.current_target[1] > self.screen_height/4):
            self.move_down()
        elif (self.rect.y > (self.screen_height / 4 * 3)) and (self.current_target[1] < (self.screen_height / 4 * 3)):
            self.move_up()
        if self.vision_square.collidelist(game_object_list) >=0:
            possible_path = self.draw_row_vision_squares(self.vision_square.x, game_object_list)
            self.move_according_current_position(possible_path)

    def move_according_current_position(self,vision_list):
        path = []
        # checks the row of vision cubes and sorts by closest to the boat
        for c in vision_list:
            path.append([c[0],c[1],abs(self.rect.y -c[1])])
            path.sort(key=lambda x: x[2])
        self.current_target =  [path[0][0],path[0][1]]
        # checks if the boat is above or below the safest path
        if self.current_target[1] != self.rect.y:
            # checks if the boat is below the path and if the boat is moving down
            if self.current_target[1] < self.rect.y:
                self.move_up()
            elif self.current_target[1] > self.rect.y:
                self.move_down()
        else:
            # makes boat float forward by removing any remaining vertical velocity
            # to make npc reaction feel faster
            self.velocity[1] = 0

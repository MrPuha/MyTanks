import arcade
from settings import *

class Base(arcade.Sprite):
    def __init__(self, image, IsGreen, window):
        super().__init__(image, 1)
        self.window = window
        self.IsGreen = IsGreen
        if self.IsGreen == True:
            self.health = 25
        else:
            self.health = 100
        self.center_y = WINDOW_HEIGHT/2
        if IsGreen == True:
            self.center_x = 150
        else:
            self.center_x = WINDOW_WIDTH-150
    def draw(self):
        super().draw()
        if self.health > 0:
            if self.IsGreen == True:
                arcade.draw_rectangle_outline(self.center_x, self.center_y + 150, 150, 20, arcade.color.BLACK)
                arcade.draw_rectangle_filled(self.center_x - (100-self.health*4)/1.3, self.center_y + 150, self.health * 6, 19, arcade.color.GREEN)         
            else:
                arcade.draw_rectangle_outline(self.center_x, self.center_y + 150, 150, 20, arcade.color.BLACK)
                arcade.draw_rectangle_filled(self.center_x - (100-self.health)/1.3, self.center_y + 150, self.health * 1.5, 19, arcade.color.GREEN)
        else:
            if self.IsGreen == True:
                self.window.game_over = True
            else:
                self.window.win = True
        
import arcade
from settings import *
import tank
import base


class Window(arcade.Window):
    def __init__(self):
        super().__init__(WINDOW_WIDTH, WINDOW_HEIGHT, "Tanks")
        self.bg = arcade.load_texture("materials/background.png")
        self.gtank = tank.GTank(self)
        self.GBase = base.Base("materials/green_base.png", True, self)
        self.RBase = base.Base("materials/red_base.png", False, self)
        self.game_over = False
        self.win = False
        self.rtanks = []
        self.bullets = arcade.SpriteList()
        for i in range(1, 4):
            rtank = tank.RTank(self)
            rtank.center_x = WINDOW_WIDTH - 300
            rtank.center_y = i * 200 - 50
            self.rtanks.append(rtank)
    def on_draw(self):
        arcade.draw_texture_rectangle(WINDOW_WIDTH/2, WINDOW_HEIGHT/2, WINDOW_WIDTH, WINDOW_HEIGHT, self.bg)
        self.gtank.draw()
        self.GBase.draw()
        self.RBase.draw()
        self.bullets.draw()
        for i in self.rtanks:
            i.draw()
        if self.game_over == True:
            arcade.draw_text("Вы проиграли!", WINDOW_WIDTH/2, 600, arcade.color.RED, 40, anchor_x = "center")
        if self.win == True:
            arcade.draw_text("Вы победили!", WINDOW_WIDTH/2, 600, arcade.color.RED, 40, anchor_x = "center")
    def update(self, delta_time):
        if self.game_over == True or self.win == True:
            return
        self.gtank.update()
        self.GBase.update()
        self.RBase.update()
        self.bullets.update()
        for i in self.rtanks:
            i.update()
    def on_key_press(self, key, modifiers):
        if key == arcade.key.A:
            self.gtank.left_rotation = True
        if key == arcade.key.D:
            self.gtank.right_rotation = True
        if key == arcade.key.S:
            self.gtank.moveback = True
        if key == arcade.key.W:
            self.gtank.moveforward = True
        if key == arcade.key.SPACE:
            self.gtank.shooting()
    def on_key_release(self, key, modifiers):
        if key == arcade.key.A:
            self.gtank.left_rotation = False
        if key == arcade.key.D:
            self.gtank.right_rotation = False   
        if key == arcade.key.S:
            self.gtank.moveback = False
        if key == arcade.key.W:
            self.gtank.moveforward = False



window = Window()
arcade.run()
import arcade
import math
import time
import random

class Tank(arcade.Sprite):
    def __init__(self, image, health, damage, window):
        super().__init__(image, 0.15)
        self.health = health
        self.maxhealth = health
        self.damage = damage
        self.window = window
        self.speed = 5
        self.active = True
        self.sin =  0
        self.cos = 0
    def update(self):
        self.angle = self.angle + self.change_angle
        self.center_x = self.center_x + self.change_x
        self.center_y = self.center_y + self.change_y
        self.sin = math.sin(math.radians(self.angle))
        self.cos = math.cos(math.radians(self.angle))
    def draw(self):
        super().draw()
        if self.health > 0:
            arcade.draw_rectangle_outline(self.center_x, self.center_y + 60, 100, 15, arcade.color.BLACK)
            arcade.draw_rectangle_filled(self.center_x - (self.maxhealth-self.health)/2*10, self.center_y + 60, self.health * (100/self.maxhealth), 14, arcade.color.GREEN)
        else:
            self.active = False


class GTank(Tank):
    def __init__(self, window):
        super().__init__("materials/green.png", 10, 2,window)
        self.center_x = 100
        self.center_y = 100
        self.left_rotation = False
        self.right_rotation = False
        self.moveforward = False
        self.moveback = False
        self.gbroken = arcade.load_texture("materials/green_broken.png")
        self.cur_time = time.time()
        
    def update(self):
        if self.active == True:
            super().update()
            if self.left_rotation == self.right_rotation:
                self.change_angle = 0
            elif self.left_rotation == True:
                self.change_angle = 7
            elif self.right_rotation == True:
                self.change_angle = -7
            if self.moveback == self.moveforward:
                self.change_x = 0
                self.change_y = 0
            elif self.moveback == True:
                self.change_x = -self.speed * self.cos
                self.change_y = -self.speed * self.sin
            elif self.moveforward == True:
                self.change_x = self.speed * self.cos
                self.change_y = self.speed * self.sin
            if self.center_x < 30:        
                self.center_x = 30
            elif self.center_x > 1470:     
                self.center_x = 1470
            if self.center_y < 30:        
                self.center_y = 30
            elif self.center_y > 670:     
                self.center_y = 670
        else:
            self.texture = self.gbroken
            self.window.game_over = True
    def shooting(self):
        if self.active == True:
            if time.time() - self.cur_time >= 0.3:
                bullet = Bullet("materials/green_bullet.png", True, self.window, self.sin, self.cos, self.angle, 3)
                self.window.bullets.append(bullet)
                bullet.center_x = self.center_x
                bullet.center_y = self.center_y
                self.cur_time = time.time()

class RTank(Tank):
    def __init__(self, window):
        super().__init__("materials/red.png", 10, 2, window)
        self.cur_time = time.time()
        self.rbroken = arcade.load_texture("materials/red_broken.png")
    def update(self):
        if self.active == True:      
            super().update()
            self.center_x = self.center_x + self.change_x
            self.angle = 180
            distance1 = arcade.get_distance_between_sprites(self.window.gtank, self)
            distance2 = arcade.get_distance_between_sprites(self.window.GBase, self)
            if distance1 < 450 and self.window.gtank.active == True:
                self.change_x = 0
                delta_x1 = self.window.gtank.center_x - self.center_x
                delta_y1 = self.window.gtank.center_y - self.center_y
                self.angle = math.degrees(math.atan2(delta_y1, delta_x1))
                self.shooting()
            elif distance2 > 350:
                if self.change_x == 0:
                    self.change_x = -0.5
                if self.change_x >= 0:
                    self.change_x = -0.1
                random_speed = random.uniform(-0.1, 0.1)
                self.change_x = self.change_x + random_speed
                self.angle = 180
            else:
                self.change_x = 0
                delta_x2 = self.window.GBase.center_x - self.center_x
                delta_y2 = self.window.GBase.center_y - self.center_y
                self.angle = math.degrees(math.atan2(delta_y2, delta_x2))
                self.shooting()
        else:
            self.texture = self.rbroken
    def shooting(self):
            if time.time() - self.cur_time >= 1:
                bullet = Bullet("materials/red_bullet.png", False, self.window, self.sin, self.cos, self.angle, 0.5)
                self.window.bullets.append(bullet)
                bullet.center_x = self.center_x
                bullet.center_y = self.center_y
                self.cur_time = time.time()


class Bullet(arcade.Sprite):
    def __init__(self, image, IsGreen, window, speedy, speedx, angle, damage):
        super().__init__(image, 0.2)
        self.image = image
        self.IsGreen = IsGreen
        self.window = window
        self.damage = damage
        self.change_x = speedx * 10
        self.change_y = speedy * 10
        self.angle = angle
    def update(self):
        self.center_x = self.center_x + self.change_x
        self.center_y = self.center_y + self.change_y
        if arcade.check_for_collision(self, self.window.GBase):
            self.window.GBase.health = self.window.GBase.health - self.damage
            self.kill()
        if arcade.check_for_collision(self, self.window.RBase):
            self.window.RBase.health = self.window.RBase.health - self.damage
            self.kill()
        if arcade.check_for_collision(self, self.window.gtank) and self.IsGreen == False:
            self.window.gtank.health = self.window.gtank.health -self.damage
            self.kill()

        if self.IsGreen == True:
            for i in self.window.rtanks:
                if arcade.check_for_collision(self, i):
                    i.health = i.health - self.damage
                    self.kill()
        else:       
            if arcade.check_for_collision(self, self.window.gtank):
                self.window.gtank.health = self.window.gtank.health - self.damage
                self.kill()
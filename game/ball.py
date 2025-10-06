import pygame
import random

class Ball:
    def __init__(self, x, y, width, height, screen_width, screen_height):
        self.original_x = x
        self.original_y = y
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.velocity_x = random.choice([-5, 5])
        self.velocity_y = random.choice([-3, 3])

        self.engine = None  # reference to GameEngine for sounds

    def move(self):
        self.x += self.velocity_x
        self.y += self.velocity_y

        if self.y <= 0:
            self.y = 0
            self.velocity_y *= -1
            if self.engine:
                pygame.mixer.Sound.play(self.engine.sound_wall)
        elif self.y + self.height >= self.screen_height:
            self.y = self.screen_height - self.height
            self.velocity_y *= -1
            if self.engine:
                pygame.mixer.Sound.play(self.engine.sound_wall)

    def check_collision(self, player, ai):
        if self.rect().colliderect(player.rect()):
            self.x = player.rect().left - self.width
            self.velocity_x *= -1
            offset = (self.y + self.height / 2) - (player.y + player.height / 2)
            self.velocity_y = offset / (player.height / 2) * 5
            if self.engine:
                pygame.mixer.Sound.play(self.engine.sound_paddle)

        if self.rect().colliderect(ai.rect()):
            self.x = ai.rect().right
            self.velocity_x *= -1
            offset = (self.y + self.height / 2) - (ai.y + ai.height / 2)
            self.velocity_y = offset / (ai.height / 2) * 5
            if self.engine:
                pygame.mixer.Sound.play(self.engine.sound_paddle)

    def reset(self):
        self.x = self.original_x
        self.y = self.original_y
        self.velocity_x *= -1
        self.velocity_y = random.choice([-3, 3])

    def rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)

import pygame
from code.Entity import Entity
from code.Const import WIN_HEIGHT

class Player(Entity):
    def __init__(self, name: str, position: tuple):
        super().__init__(name, position)
        self.jump_sound = pygame.mixer.Sound('./asset/jump.mp3')
        self.speed = 0

    def move(self):
        self.speed += 0.25 # gravidade do passarinho
        self.rect.y += self.speed
        if self.rect.bottom > WIN_HEIGHT:
            self.rect.bottom = WIN_HEIGHT

    def jump(self):
        self.jump_sound.play()
        self.speed = -6
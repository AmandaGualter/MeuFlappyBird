import pygame
from code.Entity import Entity
    
class Enemy(Entity):
    def __init__(self, name: str, position: tuple, flip=False):
        super().__init__(name, position)
        self.speed = 3
        self.scored = False # evita que o mesmo cano dê pontos infinitos
        if flip:
            self.surf = pygame.transform.flip(self.surf, False, True)

    def move(self):
        self.rect.x -= self.speed
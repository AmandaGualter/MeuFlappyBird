from abc import ABC, abstractmethod
import pygame.image
from code.Const import WIN_WIDTH, WIN_HEIGHT

class Entity(ABC):
    def __init__(self, name: str, position: tuple):
        self.name = name
        self.surf = pygame.image.load('./asset/' + name + '.png').convert_alpha()
        
        # estica o tamanho do cano para cobrir toda a altura da tela, facilitando a detecção de colisão
        if name == 'Enemy':
            self.surf = pygame.transform.scale(self.surf, (60, WIN_HEIGHT))
        
        self.rect = self.surf.get_rect(topleft=position)

    @abstractmethod
    def move(self):
        pass
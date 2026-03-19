from code.Entity import Entity
from code.Const import WIN_WIDTH

class Background(Entity):
    def __init__(self, name: str, position: tuple, speed: float):
        super().__init__(name, position)
        self.speed = speed

    def move(self):
        # mmove a imagem para a esquerda conforme a velocidade da camada
        self.rect.x -= self.speed
        
        if self.rect.right <= 0: # se a imagem saiu totalmente da tela pela esquerda
            # Ela pula para a direita, colando exatamente atrás da outra cópia.
            self.rect.x += self.rect.width * 2 # o dobro da largura para que o loop seja infinito
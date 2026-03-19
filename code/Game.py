import pygame
import random
from code.Const import WIN_WIDTH, WIN_HEIGHT
from code.Player import Player
from code.Enemy import Enemy

class Game:
    def __init__(self):
        pygame.init()
        self.window = pygame.display.set_mode((WIN_WIDTH, WIN_HEIGHT))
        self.font_score = pygame.font.SysFont(None, 45)
        self.font_menu = pygame.font.SysFont(None, 30)
        
        # estados do jogo: 'MENU', 'PLAYING', 'GAMEOVER'
        self.state = 'MENU'
        self.reset_game()

    def reset_game(self):
        """Reinicia as variáveis para uma nova partida"""
        self.player = Player('Player1', (50, WIN_HEIGHT // 2))
        self.enemy_list = []
        self.spawn_timer = 0
        self.score = 0

    def run(self):
        clock = pygame.time.Clock()

        while True:
            dt = clock.tick(60)
            self.window.fill((135, 206, 235)) # fundo azul

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    return
                
                if event.type == pygame.KEYDOWN:
                    if self.state == 'MENU' and event.key == pygame.K_s:
                        self.state = 'PLAYING'
                    elif self.state == 'PLAYING' and event.key == pygame.K_SPACE:
                        self.player.jump()
                    elif self.state == 'GAMEOVER':
                        if event.key == pygame.K_r: # reinicia direto
                            self.reset_game()
                            self.state = 'PLAYING'
                        elif event.key == pygame.K_m: # volta ao Menu
                            self.reset_game()
                            self.state = 'MENU'

            if self.state == 'PLAYING':
                self.update_logic(dt)
            
            self.draw_elements()
            pygame.display.flip()

    def update_logic(self, dt):
        # toda a logica de movimento, colisao e dificuldade
        self.spawn_timer += dt
        
        # Dificuldade progressiva (Aumenta a cada 5 pontos)
        current_speed = 3 + (int(self.score) // 5)

        if self.spawn_timer > 2000:
            gap_size = 150
            gap_center = random.randint(150, WIN_HEIGHT - 150)
            
            pipe_bottom = Enemy('Enemy', (WIN_WIDTH, gap_center + gap_size // 2))
            pipe_top = Enemy('Enemy', (WIN_WIDTH, gap_center - gap_size // 2 - WIN_HEIGHT), flip=True)
            
            pipe_bottom.speed = current_speed
            pipe_top.speed = current_speed
            
            self.enemy_list.append(pipe_bottom)
            self.enemy_list.append(pipe_top)
            self.spawn_timer = 0

        self.player.move()
        for enemy in self.enemy_list[:]:
            enemy.move()
            
            # pontos score
            if not enemy.scored and enemy.rect.right < self.player.rect.left:
                self.score += 0.5
                enemy.scored = True

            # colisao ou queda
            if self.player.rect.colliderect(enemy.rect) or self.player.rect.bottom >= WIN_HEIGHT:
                self.state = 'GAMEOVER'
            
            if enemy.rect.right < 0:
                self.enemy_list.remove(enemy)

    def draw_elements(self):
        """Desenha as telas dependendo do estado atual"""
        if self.state == 'MENU':
            self.draw_text("MEU FLAPPY BIRD", 40, WIN_HEIGHT // 3)
            self.draw_text("Pressione 'S' para Iniciar", 25, WIN_HEIGHT // 2)
        
        elif self.state == 'PLAYING':
            for enemy in self.enemy_list:
                self.window.blit(enemy.surf, enemy.rect)
            self.window.blit(self.player.surf, self.player.rect)
            self.draw_text(f"Pontos: {int(self.score)}", 35, 50)

        elif self.state == 'GAMEOVER':
            self.draw_text("GAME OVER", 50, WIN_HEIGHT // 3, (200, 0, 0))
            self.draw_text(f"Pontos Finais: {int(self.score)}", 30, WIN_HEIGHT // 2)
            self.draw_text("Pressione 'R' para Recomeçar", 20, WIN_HEIGHT // 2 + 50)
            self.draw_text("Pressione 'M' para o Menu", 20, WIN_HEIGHT // 2 + 80)

    def draw_text(self, text, size, y, color=(255, 255, 255)):
        """Função auxiliar para desenhar textos centralizados"""
        font = pygame.font.SysFont(None, size)
        surf = font.render(text, True, color)
        rect = surf.get_rect(center=(WIN_WIDTH // 2, y))
        self.window.blit(surf, rect)
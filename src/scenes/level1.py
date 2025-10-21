import pygame
from src.core.settings import *
from src.core.utils import load_image, draw_text
from src.entities.player import Player
from src.entities.enemy import Enemy
from src.ui.hud import HUD
from src.ui.button import Button

class Level1:
    """Escena del nivel principal del juego"""
    
    def __init__(self, game):
        """
        Inicializa el nivel 1
        
        Args:
            game: Instancia del juego principal
        """
        self.game = game
        
        # Cargar backgrounds
        try:
            self.bg_layer1 = load_image(BACKGROUND_DESERT_1, scale=(SCREEN_WIDTH, SCREEN_HEIGHT))
            self.bg_layer2 = load_image(BACKGROUND_DESERT_2, scale=(SCREEN_WIDTH, SCREEN_HEIGHT))
        except:
            # Fallback a colores sólidos
            self.bg_layer1 = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
            self.bg_layer1.fill((135, 206, 235))
            self.bg_layer2 = None
        
        # Scroll del background
        self.bg_scroll1 = 0
        self.bg_scroll2 = 0
        
        # Crear jugador y enemigo
        self.player = Player(PLAYER_START_X, GROUND_Y)
        self.enemy = Enemy(DOG_START_X, GROUND_Y)
        
        # HUD
        self.hud = HUD()
        
        # Estado del juego
        self.distance = 0
        self.game_over = False
        
        # Botón de reinicio (invisible hasta game over)
        self.restart_button = Button(
            SCREEN_WIDTH // 2,
            SCREEN_HEIGHT // 2 + 100,
            200,
            50,
            "REINTENTAR",
            self.restart
        )
        
        self.menu_button = Button(
            SCREEN_WIDTH // 2,
            SCREEN_HEIGHT // 2 + 180,
            200,
            50,
            "MENU",
            self.go_to_menu
        )
    
    def restart(self):
        """Reinicia el nivel"""
        self.game.change_scene("level1")
    
    def go_to_menu(self):
        """Vuelve al menú principal"""
        self.game.change_scene("menu")
    
    def handle_events(self, event):
        """Maneja eventos del nivel"""
        if self.game_over:
            self.restart_button.handle_event(event)
            self.menu_button.handle_event(event)
    
    def update(self, dt):
        """Actualiza el estado del nivel"""
        if not self.game_over:
            # Obtener teclas presionadas
            keys = pygame.key.get_pressed()
            
            # Actualizar jugador (ahora pasa dt para el sistema de resistencia)
            self.player.handle_input(keys)
            self.player.update(dt)
            
            # Actualizar enemigo (ahora pasamos el jugador)
            self.enemy.update(self.player.get_speed(), self.player)
            
            # Actualizar scroll del background basado en la velocidad del jugador
            # El background se mueve más lento que el personaje para efecto de profundidad
            player_speed = self.player.get_speed()
            self.bg_scroll1 += player_speed * 0.3
            self.bg_scroll2 += player_speed * 0.5
            
            # Mantener scroll en rango
            if self.bg_scroll1 >= SCREEN_WIDTH:
                self.bg_scroll1 = 0
            if self.bg_scroll2 >= SCREEN_WIDTH:
                self.bg_scroll2 = 0
            
            # Actualizar distancia basada en la posición X del jugador
            self.distance += player_speed * 0.5
            
            # Verificar colisión con enemigo (solo si no está en retroceso)
            if not self.enemy.is_retreating and self.enemy.check_collision(self.player):
                self.game_over = True
    
    def draw(self, screen):
        """Dibuja el nivel"""
        # Dibujar background con parallax
        if self.bg_layer1:
            screen.blit(self.bg_layer1, (-self.bg_scroll1, 0))
            screen.blit(self.bg_layer1, (SCREEN_WIDTH - self.bg_scroll1, 0))
        
        if self.bg_layer2:
            screen.blit(self.bg_layer2, (-self.bg_scroll2, 0))
            screen.blit(self.bg_layer2, (SCREEN_WIDTH - self.bg_scroll2, 0))
        
        # Dibujar jugador y enemigo
        screen.blit(self.player.image, self.player.rect)
        screen.blit(self.enemy.image, self.enemy.rect)
        
        # Dibujar HUD con barra de resistencia
        self.hud.draw(screen, int(self.distance), self.player.get_boost_percentage())
        
        # Dibujar pantalla de game over
        if self.game_over:
            overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
            overlay.set_alpha(200)
            overlay.fill((0, 0, 0))
            screen.blit(overlay, (0, 0))
            
            draw_text(screen, "GAME OVER", 100, SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 100, RED)
            draw_text(screen, f"Distancia: {int(self.distance)}", 50, SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2, WHITE)
            
            self.restart_button.draw(screen)
            self.menu_button.draw(screen)

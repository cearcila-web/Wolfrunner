import pygame
from src.core.settings import *
from src.core.utils import draw_text
from src.ui.button import Button

class MainMenu:
    """Escena del menú principal"""
    
    def __init__(self, game):
        """
        Inicializa el menú principal
        
        Args:
            game: Instancia del juego principal
        """
        self.game = game
        
        # Crear botones
        self.start_button = Button(
            SCREEN_WIDTH // 2,
            SCREEN_HEIGHT // 2,
            200,
            50,
            "JUGAR",
            self.start_game
        )
        
        self.quit_button = Button(
            SCREEN_WIDTH // 2,
            SCREEN_HEIGHT // 2 + 80,
            200,
            50,
            "SALIR",
            self.quit_game
        )
    
    def start_game(self):
        """Inicia el juego cambiando a level1"""
        self.game.change_scene("level1")
    
    def quit_game(self):
        """Cierra el juego"""
        self.game.running = False
    
    def handle_events(self, event):
        """Maneja eventos del menú"""
        self.start_button.handle_event(event)
        self.quit_button.handle_event(event)
    
    def update(self, dt):
        """Actualiza el menú"""
        pass
    
    def draw(self, screen):
        """Dibuja el menú"""
        screen.fill((50, 150, 200))  # Fondo azul cielo
        
        # Título
        draw_text(screen, "WOLFRUNNER", 80, SCREEN_WIDTH // 2, 150, WHITE)
        draw_text(screen, "Corre Hincha del Pereira", 40, SCREEN_WIDTH // 2, 250, YELLOW)
        
        # Botones
        self.start_button.draw(screen)
        self.quit_button.draw(screen)

import pygame
from src.core.settings import *

class Button:
    """Clase para crear botones interactivos"""
    
    def __init__(self, x, y, width, height, text, callback):
        """
        Inicializa un botón
        
        Args:
            x, y: Coordenadas del centro del botón
            width, height: Dimensiones del botón
            text: Texto a mostrar
            callback: Función a ejecutar al hacer clic
        """
        self.rect = pygame.Rect(0, 0, width, height)
        self.rect.center = (x, y)
        self.text = text
        self.callback = callback
        self.color = (0, 120, 215)
        self.hover_color = (0, 150, 255)
        self.is_hovered = False
    
    def handle_event(self, event):
        """Maneja eventos del botón"""
        if event.type == pygame.MOUSEMOTION:
            self.is_hovered = self.rect.collidepoint(event.pos)
        
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.rect.collidepoint(event.pos):
                self.callback()
    
    def draw(self, screen):
        """Dibuja el botón en pantalla"""
        color = self.hover_color if self.is_hovered else self.color
        pygame.draw.rect(screen, color, self.rect, border_radius=10)
        pygame.draw.rect(screen, WHITE, self.rect, 3, border_radius=10)
        
        # Dibujar texto
        font = pygame.font.Font(None, 36)
        text_surf = font.render(self.text, True, WHITE)
        text_rect = text_surf.get_rect(center=self.rect.center)
        screen.blit(text_surf, text_rect)

import pygame
from src.core.settings import *
from src.core.utils import draw_text

class HUD:
    """Clase para mostrar información en pantalla (Head-Up Display)"""
    
    def __init__(self):
        """Inicializa el HUD"""
        self.font = pygame.font.Font(None, 48)
        self.font_small = pygame.font.Font(None, 32)
    
    def draw(self, screen, distance, boost_percentage):
        """
        Dibuja el HUD en pantalla
        
        Args:
            screen: Superficie donde dibujar
            distance: Distancia recorrida
            boost_percentage: Porcentaje de resistencia (0-100)
        """
        # Mostrar distancia
        draw_text(screen, f"Distancia: {distance}", 36, 150, 30, WHITE)
        
        # Barra de resistencia
        bar_x = SCREEN_WIDTH - 220
        bar_y = 20
        bar_width = 200
        bar_height = 30
        
        # Fondo de la barra
        pygame.draw.rect(screen, BLACK, (bar_x - 2, bar_y - 2, bar_width + 4, bar_height + 4))
        pygame.draw.rect(screen, (50, 50, 50), (bar_x, bar_y, bar_width, bar_height))
        
        # Barra de resistencia con color según porcentaje
        fill_width = int((boost_percentage / 100) * bar_width)
        
        if boost_percentage > 60:
            bar_color = GREEN
        elif boost_percentage > 30:
            bar_color = YELLOW
        else:
            bar_color = RED
        
        if fill_width > 0:
            pygame.draw.rect(screen, bar_color, (bar_x, bar_y, fill_width, bar_height))
        
        # Texto de la barra
        draw_text(screen, "RESISTENCIA", 24, bar_x + bar_width // 2, bar_y - 15, WHITE)
        
        # Advertencia cuando la resistencia está baja
        if boost_percentage < 20:
            warning_text = "¡SALTA O REDUCE VELOCIDAD!"
            draw_text(screen, warning_text, 28, SCREEN_WIDTH // 2, 80, RED)
        
        # Mostrar instrucciones actualizadas
        draw_text(screen, "A/←: Retroceder | D/→: Acelerar | ESPACIO: Saltar", 24, SCREEN_WIDTH // 2, SCREEN_HEIGHT - 30, YELLOW)

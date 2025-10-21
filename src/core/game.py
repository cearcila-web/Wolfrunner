import pygame
from src.core.settings import *
from src.scenes.main_menu import MainMenu
from src.scenes.level1 import Level1

class Game:
    """Clase principal que maneja el flujo del juego"""
    
    def __init__(self):
        """Inicializa el juego y sus componentes"""
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption(GAME_TITLE)
        self.clock = pygame.time.Clock()
        self.running = True
        
        # Escenas del juego
        self.current_scene = "menu"
        self.scenes = {
            "menu": MainMenu(self),
            "level1": Level1(self)
        }
    
    def change_scene(self, scene_name):
        """
        Cambia la escena actual del juego
        
        Args:
            scene_name: Nombre de la escena a cargar
        """
        if scene_name in self.scenes:
            # Reiniciar la escena si es level1
            if scene_name == "level1":
                self.scenes["level1"] = Level1(self)
            self.current_scene = scene_name
    
    def run(self):
        """Loop principal del juego"""
        while self.running:
            dt = self.clock.tick(FPS) / 1000.0  # Delta time en segundos
            
            # Obtener escena actual
            scene = self.scenes[self.current_scene]
            
            # Manejar eventos
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                scene.handle_events(event)
            
            # Actualizar escena
            scene.update(dt)
            
            # Dibujar escena
            scene.draw(self.screen)
            
            # Actualizar pantalla
            pygame.display.flip()

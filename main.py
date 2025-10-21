import pygame
import sys
from src.core.game import Game

def main():
    """Punto de entrada principal del juego Wolfrunner"""
    pygame.init()
    
    # Crear instancia del juego
    game = Game()
    
    # Ejecutar el juego
    game.run()
    
    # Salir limpiamente
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()

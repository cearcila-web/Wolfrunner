import pygame
import os

def load_image(path, scale=None):
    """
    Carga una imagen desde la ruta especificada
    
    Args:
        path: Ruta del archivo de imagen
        scale: Tupla (width, height) para escalar la imagen
    
    Returns:
        Surface de pygame con la imagen cargada
    """
    try:
        image = pygame.image.load(path).convert_alpha()
        if scale:
            image = pygame.transform.scale(image, scale)
        return image
    except pygame.error as e:
        print(f"Error al cargar imagen {path}: {e}")
        # Retornar superficie placeholder
        surf = pygame.Surface((50, 50))
        surf.fill((255, 0, 255))
        return surf

def load_animation_frames(frame_paths, scale=None):
    """
    Carga múltiples frames de animación desde una lista de rutas
    
    Args:
        frame_paths: Lista de rutas de archivos
        scale: Tupla (width, height) para escalar las imágenes
    
    Returns:
        Lista de Surfaces de pygame
    """
    frames = []
    for path in frame_paths:
        frames.append(load_image(path, scale))
    return frames

def draw_text(surface, text, size, x, y, color=(255, 255, 255), font_name=None):
    """
    Dibuja texto en la superficie especificada
    
    Args:
        surface: Superficie donde dibujar
        text: Texto a dibujar
        size: Tamaño de la fuente
        x, y: Coordenadas donde dibujar
        color: Color del texto (RGB)
        font_name: Nombre de la fuente (None para default)
    """
    font = pygame.font.Font(font_name, size)
    text_surface = font.render(text, True, color)
    text_rect = text_surface.get_rect(center=(x, y))
    surface.blit(text_surface, text_rect)

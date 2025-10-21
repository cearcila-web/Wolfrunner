import pygame
from src.core.settings import *
from src.core.utils import load_animation_frames

class Player(pygame.sprite.Sprite):
    """Clase que representa al jugador (hincha del Deportivo Pereira)"""
    
    def __init__(self, x, y):
        """
        Inicializa al jugador
        
        Args:
            x: Posición X inicial
            y: Posición Y inicial (suelo)
        """
        super().__init__()
        
        # Cargar frames de animación
        self.frames = load_animation_frames(PLAYER_RUNNING_FRAMES, scale=(120, 120))
        self.current_frame = 0
        self.animation_counter = 0
        
        # Configurar imagen y rect
        self.image = self.frames[0]
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.bottom = y
        
        # Física
        self.velocity_y = 0
        self.is_jumping = False
        self.ground_y = y
        
        # Movimiento
        self.base_speed = PLAYER_BASE_SPEED
        self.boost_speed = PLAYER_BOOST_SPEED
        self.current_speed = self.base_speed
        
        # Sistema de resistencia
        self.boost_time = BOOST_MAX_DURATION  # Tiempo restante de boost
        self.is_boosting = False
        self.boost_depleted = False  # Flag para cuando se agota la resistencia
        
    def handle_input(self, keys):
        """
        Maneja la entrada del teclado
        
        Args:
            keys: Estado de las teclas (pygame.key.get_pressed())
        """
        # Acelerar con D o flecha derecha (ahora mueve al jugador hacia adelante)
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            if self.boost_time > 0:
                self.current_speed = self.boost_speed
                self.is_boosting = True
                # Mover al jugador hacia la derecha
                self.rect.x += self.boost_speed
                # Limitar al borde derecho de la pantalla
                if self.rect.right > SCREEN_WIDTH - 50:
                    self.rect.right = SCREEN_WIDTH - 50
            else:
                # Si se agotó la resistencia, vuelve a velocidad base
                self.current_speed = self.base_speed
                self.is_boosting = False
                self.boost_depleted = True
                # Mover a velocidad base
                self.rect.x += self.base_speed
                if self.rect.right > SCREEN_WIDTH - 50:
                    self.rect.right = SCREEN_WIDTH - 50
        else:
            self.current_speed = self.base_speed
            self.is_boosting = False
            self.boost_depleted = False
            # Movimiento base automático (puede desactivarse si quieres)
            self.rect.x += self.base_speed * 0.5  # Movimiento lento automático
            if self.rect.right > SCREEN_WIDTH - 50:
                self.rect.right = SCREEN_WIDTH - 50
        
        # Moverse hacia atrás con A o flecha izquierda
        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            self.rect.x -= self.base_speed
            # Limitar al borde izquierdo
            if self.rect.left < 50:
                self.rect.left = 50
        
        # Saltar con espacio
        if keys[pygame.K_SPACE] and not self.is_jumping:
            self.jump()
    
    def jump(self):
        """Hace que el jugador salte"""
        self.velocity_y = PLAYER_JUMP_STRENGTH
        self.is_jumping = True
    
    def update(self, dt):
        """
        Actualiza el estado del jugador
        
        Args:
            dt: Delta time en segundos
        """
        # Actualizar sistema de resistencia
        if self.is_boosting:
            # Reducir tiempo de boost disponible
            self.boost_time -= dt
            if self.boost_time <= 0:
                self.boost_time = 0
                self.boost_depleted = True
        else:
            # Recuperar resistencia cuando no está acelerando
            if self.boost_time < BOOST_MAX_DURATION:
                self.boost_time += BOOST_RECOVERY_RATE * dt
                if self.boost_time > BOOST_MAX_DURATION:
                    self.boost_time = BOOST_MAX_DURATION
                    self.boost_depleted = False
        
        # Aplicar gravedad
        if self.is_jumping:
            self.velocity_y += PLAYER_GRAVITY
            self.rect.y += self.velocity_y
            
            # Verificar si tocó el suelo
            if self.rect.bottom >= self.ground_y:
                self.rect.bottom = self.ground_y
                self.is_jumping = False
                self.velocity_y = 0
        
        # Actualizar animación de correr
        self.animation_counter += ANIMATION_SPEED
        if self.animation_counter >= 1:
            self.animation_counter = 0
            self.current_frame = (self.current_frame + 1) % len(self.frames)
            self.image = self.frames[self.current_frame]
    
    def get_speed(self):
        """Retorna la velocidad actual del jugador"""
        return self.current_speed
    
    def get_boost_percentage(self):
        """Retorna el porcentaje de resistencia disponible (0-100)"""
        return (self.boost_time / BOOST_MAX_DURATION) * 100
    
    def is_boost_depleted(self):
        """Retorna True si la resistencia está agotada"""
        return self.boost_depleted

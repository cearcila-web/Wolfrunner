import pygame
import random
from src.core.settings import *
from src.core.utils import load_animation_frames

class Enemy(pygame.sprite.Sprite):
    """Clase que representa al perro enemigo que persigue al jugador"""
    
    def __init__(self, x, y):
        """
        Inicializa al enemigo
        
        Args:
            x: Posición X inicial
            y: Posición Y inicial (suelo)
        """
        super().__init__()
        
        # Cargar frames de animación del perro
        self.frames_right = load_animation_frames(DOG_RUNNING_FRAMES, scale=(120, 100))
        # Crear frames volteados para cuando mire a la izquierda
        self.frames_left = [pygame.transform.flip(frame, True, False) for frame in self.frames_right]
        
        self.current_frame = 0
        self.animation_counter = 0
        
        # Configurar imagen y rect
        self.image = self.frames_right[0]
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.bottom = y
        
        # Velocidad y sprint
        self.base_speed = DOG_BASE_SPEED
        self.sprint_speed = DOG_SPRINT_SPEED
        self.catchup_speed = DOG_CATCHUP_SPEED
        self.current_speed = self.base_speed
        
        # Control de sprint
        self.is_sprinting = False
        self.sprint_timer = 0
        self.sprint_cooldown_timer = 0
        
        # Control de dirección y retroceso
        self.facing_right = True
        self.is_retreating = False
        self.retreat_target_x = 0
        self.retreat_start_x = 0
        
        # Control de velocidad de alcance (cuando el jugador agota resistencia)
        self.is_catching_up = False
        
    def update(self, player_speed, player):
        """
        Actualiza el estado del enemigo
        
        Args:
            player_speed: Velocidad actual del jugador
            player: Instancia del jugador para verificar saltos y resistencia
        """
        # Verificar si el jugador está saltando sobre el perro
        if player.is_jumping and not self.is_retreating:
            # Verificar si el jugador está cerca y en el aire
            if abs(player.rect.centerx - self.rect.centerx) < 150 and player.rect.bottom < self.rect.top + 50:
                self.start_retreat()
        
        # Verificar si el jugador agotó su resistencia
        if player.is_boost_depleted() and not self.is_retreating:
            self.is_catching_up = True
        else:
            if not self.is_retreating:
                self.is_catching_up = False
        
        # Manejar retroceso
        if self.is_retreating:
            self.handle_retreat()
        else:
            # Comportamiento normal de persecución
            self.handle_chase()
        
        # Actualizar animación
        self.update_animation()
    
    def handle_chase(self):
        """Maneja el comportamiento de persecución normal"""
        # Si está alcanzando al jugador (resistencia agotada)
        if self.is_catching_up:
            self.current_speed = self.catchup_speed
        else:
            # Manejar sprint
            if self.is_sprinting:
                self.sprint_timer += 1
                if self.sprint_timer >= DOG_SPRINT_DURATION:
                    # Terminar sprint
                    self.is_sprinting = False
                    self.sprint_timer = 0
                    self.sprint_cooldown_timer = DOG_SPRINT_COOLDOWN
                    self.current_speed = self.base_speed
            else:
                # Actualizar cooldown
                if self.sprint_cooldown_timer > 0:
                    self.sprint_cooldown_timer -= 1
                else:
                    # Probabilidad de iniciar sprint
                    if random.random() < 0.01:  # 1% de probabilidad por frame
                        self.start_sprint()
        
        # Mover al perro hacia la derecha (persiguiendo)
        self.rect.x += self.current_speed
        self.facing_right = True
    
    def handle_retreat(self):
        """Maneja el comportamiento de retroceso cuando el jugador salta"""
        distance_traveled = abs(self.rect.x - self.retreat_start_x)
        
        if distance_traveled < DOG_RETREAT_DISTANCE:
            # Moverse hacia la izquierda
            self.rect.x -= self.base_speed * 1.5
            self.facing_right = False
        else:
            # Terminar retroceso y volver a perseguir
            self.is_retreating = False
            self.facing_right = True
            self.is_catching_up = False
    
    def start_sprint(self):
        """Inicia un micro-avance rápido del perro"""
        if not self.is_catching_up:  # No hacer sprint si ya está alcanzando
            self.is_sprinting = True
            self.current_speed = self.sprint_speed
    
    def start_retreat(self):
        """Inicia el retroceso del perro cuando el jugador salta"""
        self.is_retreating = True
        self.retreat_start_x = self.rect.x
        self.is_sprinting = False
        self.is_catching_up = False
        self.current_speed = self.base_speed
    
    def update_animation(self):
        """Actualiza la animación del perro según su dirección"""
        self.animation_counter += ANIMATION_SPEED
        if self.animation_counter >= 1:
            self.animation_counter = 0
            self.current_frame = (self.current_frame + 1) % len(self.frames_right)
            
            # Usar frames correctos según la dirección
            if self.facing_right:
                self.image = self.frames_right[self.current_frame]
            else:
                self.image = self.frames_left[self.current_frame]
    
    def check_collision(self, player):
        """
        Verifica si el perro alcanzó al jugador
        
        Args:
            player: Instancia del jugador
        
        Returns:
            True si hay colisión, False en caso contrario
        """
        return self.rect.colliderect(player.rect)

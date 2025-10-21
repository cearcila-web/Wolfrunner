import pygame

# Configuración de la ventana
SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720
FPS = 60
GAME_TITLE = "Wolfrunner"

# Colores
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 100, 255)
YELLOW = (255, 255, 0)
ORANGE = (255, 165, 0)

# Configuración del jugador
PLAYER_BASE_SPEED = 5
PLAYER_BOOST_SPEED = 8
PLAYER_HORIZONTAL_SPEED = 7  # Velocidad de movimiento lateral (izquierda/derecha)
PLAYER_JUMP_STRENGTH = -18
PLAYER_GRAVITY = 0.8
PLAYER_START_X = 200
PLAYER_MIN_X = 50  # Límite izquierdo de la pantalla
PLAYER_MAX_X = SCREEN_WIDTH - 150  # Límite derecho de la pantalla

# Sistema de resistencia (cambiado a 15 segundos)
BOOST_MAX_DURATION = 15.0  # Segundos máximos de aceleración continua
BOOST_RECOVERY_RATE = 1.0  # Segundos para recuperar por segundo sin acelerar

# Configuración del perro enemigo
DOG_BASE_SPEED = 4.5
DOG_SPRINT_SPEED = 9
DOG_CATCHUP_SPEED = 8  # Velocidad cuando iguala al jugador tras 15 segundos
DOG_SPRINT_DURATION = 60  # frames
DOG_SPRINT_COOLDOWN = 180  # frames
DOG_START_X = -100
DOG_RETREAT_DISTANCE = 150  # Distancia que retrocede cuando el jugador salta

# Configuración del suelo (ajustado según desert-1.jpg)
GROUND_Y = 626

# Configuración del scroll del background
BACKGROUND_SCROLL_SPEED = 2

# Rutas de assets
BACKGROUND_DESERT_1 = "assets/images/background/desert/desert (1).png"
BACKGROUND_DESERT_2 = "assets/images/background/desert/desert (2).png"
BACKGROUND_FOREST_1 = "assets/images/background/forest/forest (1).png"
BACKGROUND_FOREST_2 = "assets/images/background/forest/forest (2).png"
BACKGROUND_FOREST_3 = "assets/images/background/forest/forest (3).png"

# Ruta de animaciones del jugador
PLAYER_RUNNING_FRAMES = [
    "assets/images/player/running_movement/runnning (0).png",
    "assets/images/player/running_movement/runnning (1).png",
    "assets/images/player/running_movement/runnning (2).png",
    "assets/images/player/running_movement/runnning (3).png",
    "assets/images/player/running_movement/runnning (4).png",
    "assets/images/player/running_movement/runnning (5).png",
    "assets/images/player/running_movement/runnning (6).png",
    "assets/images/player/running_movement/runnning (7).png",
    "assets/images/player/running_movement/runnning (8).png",
]

# Ruta de animaciones del perro
DOG_RUNNING_FRAMES = [
    "assets/images/dog/running_dog (1).png",
    "assets/images/dog/running_dog (2).png",
    "assets/images/dog/running_dog (3).png",
    "assets/images/dog/running_dog (4).png",
    "assets/images/dog/running_dog (5).png",
    "assets/images/dog/running_dog (6).png",
    "assets/images/dog/running_dog (7).png",
    "assets/images/dog/running_dog (8).png",
    "assets/images/dog/running_dog (9).png",
]

# Animación
ANIMATION_SPEED = 0.15

import os

# --- Window ---
SCREEN_W = 900
SCREEN_H = 500
FPS      = 60
TITLE    = "Hero Duck - Save the Baby!"

# --- Directories ---
BASE_DIR = os.path.dirname(__file__)
IMG_DIR  = os.path.join(BASE_DIR, "image")
SND_DIR  = os.path.join(BASE_DIR, "sound")

# --- Physics ---
GRAVITY       = 0.5
FLY_SPEED     = 4       # vertical speed when flying up/down
MOVE_SPEED    = 4       # horizontal speed
BULLET_SPEED  = 9       # hero egg speed
CROC_BULLET_S = 5       # croc fire speed

# --- Entity sizes ---
DUCK_W, DUCK_H   = 70, 70
CROC_W, CROC_H   = 90, 70
COIN_W, COIN_H   = 30, 30   # egg used as coin
DOOR_W, DOOR_H   = 100, 200
BABY_W, BABY_H   = 90, 90
FIRE_W, FIRE_H   = 28, 28   # crocodile fire bullet

# --- Ground / flight ceiling ---
GROUND_Y = SCREEN_H - 120   # y where feet touch ground
CEIL_Y   = 10               # highest the hero can fly

# --- Level config (bg, croc count, croc speed, croc shoot) ---
LEVELS = {
    1:  {"bg": "bg1",  "crocs": 2, "croc_speed": 2, "croc_shoot": 140},
    2:  {"bg": "bg2",  "crocs": 2, "croc_speed": 2, "croc_shoot": 125},
    3:  {"bg": "bg3",  "crocs": 3, "croc_speed": 3, "croc_shoot": 115},
    4:  {"bg": "bg4",  "crocs": 3, "croc_speed": 3, "croc_shoot": 105},
    5:  {"bg": "bg5",  "crocs": 4, "croc_speed": 3, "croc_shoot": 95},
    6:  {"bg": "bg6",  "crocs": 4, "croc_speed": 4, "croc_shoot": 85},
    7:  {"bg": "bg7",  "crocs": 5, "croc_speed": 4, "croc_shoot": 78},
    8:  {"bg": "bg8",  "crocs": 5, "croc_speed": 4, "croc_shoot": 72},
    9:  {"bg": "bg9",  "crocs": 6, "croc_speed": 5, "croc_shoot": 65},
    10: {"bg": "bg10", "crocs": 6, "croc_speed": 5, "croc_shoot": 60},
}
MAX_LEVEL = 10

# --- Colors ---
WHITE  = (255, 255, 255)
BLACK  = (0,   0,   0)
YELLOW = (255, 220, 0)
GREEN  = (50,  180, 50)
RED    = (200, 40,  40)
GRAY   = (130, 130, 130)
BROWN  = (139, 90,  43)
ORANGE = (255, 140, 0)

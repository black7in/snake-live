import os
SCALE = float(os.getenv("GAME_SCALE", "1.0"))  # local: GAME_SCALE=0.5

WINDOW_WIDTH  = int(720  * SCALE)   # 540
WINDOW_HEIGHT = int(1280 * SCALE)   # 960

HUD_HEIGHT    = int(160 * SCALE)    # 120
FOOTER_HEIGHT = int(120 * SCALE)    # 90
GAME_AREA_TOP    = HUD_HEIGHT
GAME_AREA_HEIGHT = WINDOW_HEIGHT - HUD_HEIGHT - FOOTER_HEIGHT  # 750
GAME_AREA_WIDTH  = WINDOW_WIDTH                                 # 540

CELL_SIZE = int(40 * SCALE)           # 20 en local, 40 en produccion
COLS = GAME_AREA_WIDTH  // CELL_SIZE  # 18
ROWS = GAME_AREA_HEIGHT // CELL_SIZE  # 25

BASE_FPS = 10

# Colors
BLACK        = (0,   0,   0)
DARK_BG      = (10,  10,  10)
GRID_COLOR   = (20,  20,  20)
GREEN_HEAD   = (0,   255, 65)
GREEN_BODY   = (0,   180, 45)
GREEN_SHADOW = (0,   100, 25)
RED          = (220, 30,  30)
WHITE        = (255, 255, 255)
GRAY         = (100, 100, 100)
TONGUE_COLOR = (220, 20,  60)
EYE_WHITE    = (240, 240, 240)
EYE_PUPIL    = (15,  15,  15)

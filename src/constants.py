BASE_SCREEN_SIZE: tuple[int, int] = (1000, 800)
TICK_RATE: int = 60
TICK_TIME: float = 1.0 / TICK_RATE
FRAME_RATE: int = -1 # без ограничений
ANIMATION_FRAME_RATE: int = 60
DEATH_LOOP_TIME: float = 0.25
DEBUG_FONT_PATH = "font\\debug.otf"

BASE_PALETTE: dict[str, dict[str, tuple[int, int, int]]] = {
    "GLOBAL": {
        "debug_text": (255, 255, 255),
    },
    "Game": {
        "back_ground": (25, 26, 27),
        "back_panel": (18, 19, 20),
        "main_line": (204, 204, 204),
    }
}
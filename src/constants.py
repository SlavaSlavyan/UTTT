PROGRAM_VERSION: tuple[str, int, int, int] = ("DEV", 3, 0, 0)
BASE_SCREEN_SIZE: tuple[int, int] = (800, 800)
BASE_FRAME_RATE: int = -1
BOLD_FONT_PATH: str = "font\\bold.ttf"
DEBUG_FONT_PATH: str = "font\\debug.otf"
REGULAR_FONT_PATH: str = "font\\regular.ttf"
DEBUG_TEXT_POS: tuple[int, int] = (0, 0)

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
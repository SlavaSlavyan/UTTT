import pygame
import src.constants as constants
from typing import Final

class DebugManager():
    
    @staticmethod
    def display() -> pygame.Surface:
        
        pass

    @staticmethod
    def load_debug_font() -> pygame.font.Font:
        return pygame.font.Font(constants.DEBUG_FONT_PATH, 8)
    
    debug_font: Final[pygame.font.Font] = load_debug_font()
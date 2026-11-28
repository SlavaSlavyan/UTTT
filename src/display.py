import pygame
import constants
from typing import Final

class Display:
    
    @staticmethod
    def main():
        
        Display.Screen.fill((0, 0, 255))
        pygame.display.flip()
    
    @staticmethod
    def _setScreen() -> pygame.Surface:
        return pygame.display.set_mode(constants.BASE_SCREEN_SIZE, pygame.RESIZABLE)
    
    Screen: Final[pygame.Surface] = _setScreen()
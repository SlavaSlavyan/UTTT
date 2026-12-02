import pygame
import math
import src.display as display

class Display: # не работает :(
    
    @staticmethod
    def main() -> None:
        
        offset: int = min(display.Display.Screen.get_size()) // 4
        coordinate: list[float] = list(Display.asset.get_rect(center = display.Display.Screen.get_rect().center))
        
        coordinate[0] += math.sin(Display.offset) * offset
        coordinate[1] += math.cos(Display.offset) * offset
        
        display.Display.Screen.blit(Display.asset, coordinate)
        
        Display.offset += 0.1 * display.Display.Speed
    
    @staticmethod
    def resize() -> None:
        Display.asset = Display.create_circle()
    
    @staticmethod
    def create_circle() -> pygame.Surface:
        
        size: int = min(display.Display.Screen.get_size()) // 2
        surface: pygame.Surface = pygame.Surface((size, size), pygame.SRCALPHA)
        
        pygame.draw.circle(surface,
                           (255, 255, 255),
                           surface.get_rect().center,
                           size // 2)
        
        return surface
        
    asset: pygame.Surface
    offset: float = 0
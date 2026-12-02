import pygame
import src.display as display

CELL_SIZE = 50
CELL_WIDTH = 1

PALLETE: list[tuple[int, int, int]] = [
    (249, 10, 252)
]

class Display: # не работает :(
    
    @staticmethod
    def main():
        
        offset: float = Display.offset
        
        while offset < display.Display.Screen.get_width():
            display.Display.Screen.blit(Display.assets[0], (offset,0))
            offset += CELL_SIZE
    
    @staticmethod
    def resize():
        
        Display.assets.clear()
        
        Display.assets[0] = pygame.Surface((CELL_WIDTH, display.Display.Screen.get_height()), pygame.SRCALPHA)
        Display.assets[0].fill(PALLETE[0])
        
    
    @staticmethod
    def get_assets_list() -> list[pygame.Surface]:
        
        assets: list[pygame.Surface] = []
        
        for _ in range(1):
            assets.append(pygame.Surface((0,0)))
            
        return assets
    
    assets: list[pygame.Surface] = get_assets_list()
    offset: float = 0
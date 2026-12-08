import pygame
import src.display as display
import util.debugManager as debugManager
from collections.abc import Callable
from abc import ABC, abstractmethod

class Scene(ABC):
    '''Пример сцены'''
    
    def __init__(self, initPalette: dict[str, tuple[int, int, int]]) -> None:
        self.PALETTE: dict[str, tuple[int, int, int]] = initPalette
        self.STATIC_BG_COLOR: tuple[int, int, int] = (0, 0, 0)
        self.INFO: str = "Scene info"
        
        self.REGISTERED_VARIABLES: list[tuple[str, Callable[[], object]]] = [
            ("Scene info", lambda: self.INFO),
            ("Loaded colors", lambda: len(self.PALETTE)),
        ]
        
    def __str__(self) -> str:
        return self.INFO
    
    @abstractmethod
    def display(self) -> None:
        '''Визуальный вывод сцены'''
        display.Display.Screen.fill(self.STATIC_BG_COLOR)
        
    @abstractmethod
    def resize(self) -> None:
        '''Изменение размера окна'''
        
    @abstractmethod
    def debug_mode(self) -> None:
        '''Вывод информации для debug режима'''
        
        assets: list[pygame.Surface] = []
        size: list[int] = [0, 0]
        
        for line in self.REGISTERED_VARIABLES:
            
            assets.append(debugManager.DebugManager.create_line(line))
            if assets[-1].get_width() > size[0]:
                size[0] = assets[-1].get_width()
            
            size[1] += assets[-1].get_height()
            
        if len(assets):
            surface: pygame.Surface = pygame.Surface(size, pygame.SRCALPHA)
            
            y: int = 0
            
            for asset in assets:
                surface.blit(asset, (surface.get_width() - asset.get_width(), y))
                y += asset.get_height()
                
            display.Display.Screen.blit(surface, (display.Display.Screen.get_width() - surface.get_width(), 0))
        
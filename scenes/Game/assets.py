import pygame
from src.constants import *
from util.services import Services as Util
from src.services import Services

BASE_PLATE_SIZE = min(BASE_SCREEN_SIZE) * 0.75

class Assets:
    
    @staticmethod
    def BackPanel(sizeFactor: float, color: tuple[int, int, int]) -> pygame.Surface:
        
        if not Util.Validation.CheckFloat0to1(sizeFactor):
            raise AttributeError("Размер `BackPanel` не может быть больше 1 или меньше 0")
        
        if not Util.Validation.CheckColor(color):
            raise AttributeError("Неверные значения каналов RGB у переменной `color` внутри `BackPanel`")
        
        _size = BASE_PLATE_SIZE * sizeFactor * Services.Display.GetZoom()
        _surface = pygame.Surface((_size, _size))
        
        _surface.fill(color)
        
        return _surface
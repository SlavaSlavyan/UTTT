import pygame
from src.services import Services
from src.constants import *
from collections.abc import Callable

DEBUG_TEXT_POS: tuple[int, int] = (0, 0)

REGISTERED_VALUES: list[tuple[str, Callable[[], object]]] = [
    ("FPS", lambda: round(Services.Display.GetFPS())),
    ("Screen size", lambda: f"{Services.Display.GetWidth()}x{Services.Display.GetHeight()}"),
    ("Zoom", lambda: round(Services.Display.GetZoom(), 2))
]

class Debug:
    '''Класс отладки'''
    
    @staticmethod
    def Display() -> None:
        '''Отображение отладки'''
        
        _assets: list[pygame.Surface] = []
        _size: list[int] = [0, 0]
        
        for line in REGISTERED_VALUES:
            
            _assets.append(Debug.CreateLine(line))
            if _assets[-1].get_width() > _size[0]:
                _size[0] = _assets[-1].get_width()
            
            _size[1] += _assets[-1].get_height()
            
        if len(_assets):
            surface: pygame.Surface = pygame.Surface(_size, pygame.SRCALPHA)
            
            y: int = 0
            
            for asset in _assets:
                surface.blit(asset, (0, y))
                y += asset.get_height()
                
            Services.Display.GetScreen().blit(surface, DEBUG_TEXT_POS)


    @staticmethod
    def __loadDebugFont() -> tuple[pygame.font.Font, bool]:
        '''Загрузка шрифта для отладки'''
        
        _font: pygame.font.Font
        _antialias: bool = False
        
        try:
            _font = pygame.font.Font(DEBUG_FONT_PATH, 15)
        
        except Exception as error:
            _font = pygame.font.Font(None, 15)
            _antialias = True
            print("[ERROR] Cannot load font for debug\n" + str(error))
            
        return _font, _antialias
    
    @staticmethod
    def CreateLine(line: tuple[str, Callable[[], object]]) -> pygame.Surface:
        '''Создание каждой отдельной линии отладки'''
        
        _variable: str
        
        try: 
            _variable = str(line[1]())
        except:
            _variable = "UNKNOWN"
        
        return Debug.__debugFont.render(f"{line[0]}: {_variable}", Debug.__antialias, Debug.__debugColor)
    
    pygame.font.init()
    
    __debugFont: pygame.font.Font
    __antialias: bool
    __debugFont, __antialias = __loadDebugFont()
    __debugColor: tuple[int, int, int] = (255, 255, 255)  # constants.BASE_PALETTE["GLOBAL"]["debug_text"]
    __isWorking: bool = True
    
    @staticmethod
    def IsWorking() -> bool:
        return Debug.__isWorking
    
    @staticmethod
    def SetWorking(mode: bool):
        Debug.__isWorking = mode
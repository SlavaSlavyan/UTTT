import pygame
from .constants import *
from util.services import Services as Util
from util import Clock

class Display:
    '''Класс отображения'''
    
    @staticmethod
    def Main() -> None:
        '''Главный тик отображения'''
        
        Display.__fps = Display.__calculateFPS()
        
        Util.SceneHandler.GetScene().Display()
        
        if Util.Debug.IsWorking():
            Util.Debug.Display()
            Util.SceneHandler.GetScene().DisplayDebug()
        
        pygame.display.flip()
        
    
    @staticmethod
    def __setScreen() -> pygame.Surface:
        '''Получение поверхности основного окна'''
        return pygame.display.set_mode(BASE_SCREEN_SIZE, pygame.RESIZABLE)
    
    
    @staticmethod
    def __calculateFPS() -> float:
        '''Расчёт фпс'''
        return Clock.get_fps()
    
    
    @staticmethod
    def UpdateScreenSize() -> None:
        '''Обновить переменные размера экрана'''
        Display.__width, Display.__height = Display.__screen.get_size()
    
    __screen: pygame.Surface = __setScreen()
    __width: int = __screen.get_width()
    __height: int = __screen.get_height()
    __fps: float = 0.0
    __maxFPS: int = FRAME_RATE
    __palette: dict[str, dict[str, tuple[int, int, int]]] = BASE_PALETTE
    
    @staticmethod
    def GetScreen() -> pygame.Surface:
        '''Окно программы'''
        return Display.__screen
    
    @staticmethod
    def GetWidth() -> int:
        '''Ширина окна'''
        return Display.__width
    
    @staticmethod
    def GetHeight() -> int:
        '''Высота окна'''
        return Display.__height
    
    @staticmethod
    def GetFPS() -> float:
        '''Количество кадров в секунду'''
        return Display.__fps
    
    @staticmethod
    def GetMaxFPS() -> float:
        '''Максимальное допустимое количество кадров в секунду'''
        return Display.__maxFPS
    
    @staticmethod
    def GetPalette() -> dict[str, dict[str, tuple[int, int, int]]]:
        '''Палитра цветов'''
        return Display.__palette
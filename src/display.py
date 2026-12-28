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
        Display.__speed = Display.__calculateSpeed()
        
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
    def __calculateSpeed() -> float:
        '''Расчёт скорости анимации'''
        if Display.__fps == 0:
            return 0
        
        return ANIMATION_FRAME_RATE / Display.__fps


    @staticmethod    
    def __calculateZoom() -> float:
        '''Расчёт приближения'''
        return min(Display.__screen.get_size()) / min(BASE_SCREEN_SIZE)
    
    
    @staticmethod
    def UpdateScreenSize() -> None:
        '''Обновить переменные размера экрана'''
        Display.__width, Display.__height = Display.__screen.get_size()
        Display.__zoom = Display.__calculateZoom()
    
    __screen: pygame.Surface = __setScreen()
    __width: int = __screen.get_width()
    __height: int = __screen.get_height()
    __zoom: float = 1.0
    __fps: float = 0.0
    __maxFPS: int = FRAME_RATE
    __speed: float = 0.0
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
    def GetZoom() -> float:
        '''Множитель размера окна'''
        return Display.__zoom
    
    @staticmethod
    def GetFPS() -> float:
        '''Количество кадров в секунду'''
        return Display.__fps
    
    @staticmethod
    def GetMaxFPS() -> float:
        '''Максимальное допустимое количество кадров в секунду'''
        return Display.__maxFPS
    
    @staticmethod
    def GetSpeed() -> float:
        '''Множитель скорости анимации'''
        return Display.__speed
    
    @staticmethod
    def GetPalette() -> dict[str, dict[str, tuple[int, int, int]]]:
        '''Палитра цветов'''
        return Display.__palette
    
    
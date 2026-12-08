import pygame
import src.constants as constants
import src.program as program
import util.sceneManager as SceneManager
import util.debugManager as debugManager

class _DisplayMeta(type):
    
    _screen: pygame.Surface
    _speed: float = 0.0
    
    @property
    def Screen(cls) -> pygame.Surface:
        '''Основная поверхность программы'''
        return cls._screen
    
    @Screen.setter
    def Screen(cls, value: int) -> None: # тут надо будет допилить
        
        if value == pygame.RESIZABLE:
            cls._screen = pygame.display.set_mode(constants.BASE_SCREEN_SIZE, value)
        else:
            raise AttributeError("Значение `Display.Screen` нельзя изменять (debug)")
            
    @property
    def Speed(cls) -> float:
        '''Множитель скорости анимации, в зависимости от значения FPS'''
        return cls._speed
    
    @Speed.setter
    def Speed(cls) -> None:
        raise AssertionError("Значение `Display.Speed` нельзя изменять")
    
    @classmethod
    def calculate_speed(cls) -> None:
        
        fps: float = program.Program.Clock.get_fps()
        
        if (fps == 0):
            cls._speed = 0
        else:
            cls._speed = constants.BASE_FRAME_RATE / fps
    

class Display(metaclass = _DisplayMeta):
    '''Класс отображения'''
    
    MaxFPS = constants.BASE_FRAME_RATE
    Palette = constants.BASE_PALETTE
    
    @staticmethod
    def main() -> None:
        '''Отображение отдельного кадра'''
        
        Display.calculate_speed()
        
        SceneManager.SceneManager.LoadedScene.display()
        if program.Program.debug_mode: debugManager.DebugManager.display()
        
        pygame.display.flip()

Display.Screen = pygame.RESIZABLE
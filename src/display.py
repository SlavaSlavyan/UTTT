import pygame
import src.constants as constants
import src.program as program
import util.sceneManager as SceneManager
import util.debugManager as debugManager

class _DisplayMeta(type):
    
    _screen: pygame.Surface = pygame.Surface((0,0))
    _speed: float = 0.0
    _zoom: float = 1.0
    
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
    
    @property
    def Zoom(cls) -> float:
        '''Множитель приближения, в зависимости от значения размера экрана'''
        return cls._zoom
    
    @Zoom.setter
    def Zoom(cls) -> None:
        raise AssertionError("Значение `Display.Zoom` нельзя изменять")
    
    @classmethod
    def calculate_speed(cls) -> None:
        
        fps: float = program.Program.Clock.get_fps()
        
        if (fps == 0):
            cls._speed = 0
        else:
            cls._speed = constants.BASE_FRAME_RATE / fps
    
    @classmethod        
    def calculate_zoom(cls, screen: pygame.Surface) -> None:
        cls._zoom = min(screen.get_size()) / min(constants.BASE_SCREEN_SIZE)
    

class Display(metaclass = _DisplayMeta):
    '''Класс отображения'''
    
    MaxFPS = constants.BASE_FRAME_RATE
    Palette = constants.BASE_PALETTE
    
    @staticmethod
    def main() -> None:
        '''Отображение отдельного кадра'''
        
        Display.calculate_speed()
        Display.calculate_zoom(Display.Screen)

        SceneManager.SceneManager.LoadedScene.display()
        
        if program.Program.debug_mode: 
            debugManager.DebugManager.display()
            SceneManager.SceneManager.LoadedScene.debug_mode()
        
        pygame.display.flip()

Display.Screen = pygame.RESIZABLE
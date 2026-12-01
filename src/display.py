import pygame
import src.constants as constants
import src.program as program

class _DisplayMeta(type):
    
    _screen: pygame.Surface
    _speed: float = 0.0
    
    @property
    def Screen(cls) -> pygame.Surface:
        '''Основная поверхность программы'''
        return cls._screen
    
    @Screen.setter
    def Screen(cls, value: int): # тут надо будет допилить
        
        if value == pygame.RESIZABLE:
            cls._screen = pygame.display.set_mode(constants.BASE_SCREEN_SIZE, value)
        else:
            raise AttributeError("Значение `Display.Screen` нельзя изменять (debug)")
            
    @property
    def Speed(cls) -> float:
        '''Множитель скорости анимации, в зависимости от значения FPS'''
        return cls._speed
    
    @Speed.setter
    def Speed(cls):
        raise AssertionError("Значение `Display.Speed` нельзя изменять")
    
    @classmethod
    def calculate_speed(cls):
        
        fps: float = program.Program.Clock.get_fps()
        
        if (fps == 0):
            cls._speed = 0
        else:
            cls._speed = constants.BASE_FRAME_RATE / fps
    

class Display(metaclass = _DisplayMeta):
    '''Класс отображения'''
    
    MaxFPS = constants.BASE_FRAME_RATE
    
    @staticmethod
    def main():
        '''Отображение отдельного кадра'''
        
        # проверочное заполнение экрана
        Display.Screen.fill((0, 0, 255)) 
        Display.Screen.blit(pygame.font.SysFont(None, 12).render(str(round(Display.Speed, 2)), True, (255, 255, 255)), (0, 0))
        Display.Screen.blit(pygame.font.SysFont(None, 12).render(str(round(program.Program.Clock.get_fps(), 2)), True, (255, 255, 255)), (0, 10))
        
        pygame.display.flip()

Display.Screen = pygame.RESIZABLE
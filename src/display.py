# дальше бога нет

import pygame
import constants

class _DisplayMeta(type):
    
    @property
    def Screen(cls) -> pygame.Surface:
        return cls._screen
    
    @Screen.setter
    def Screen(cls, value: int):
        
        if value == pygame.RESIZABLE:
            cls._screen = pygame.display.set_mode(constants.BASE_SCREEN_SIZE, pygame.RESIZABLE)
        

class Display(metaclass = _DisplayMeta):
    '''Класс отображения'''
    
    @staticmethod
    def main():
        '''Отображение отдельного кадра'''
        
        Display.Screen.fill((0, 0, 255))
        pygame.display.flip()
    
    _screen: pygame.Surface

Display.Screen = pygame.RESIZABLE
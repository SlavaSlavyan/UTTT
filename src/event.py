import pygame
from .services import Services

class Event:
    '''Класс работы с событиями'''
    
    @staticmethod
    def Main() -> None:
        '''Главный тик проверки'''
        
        for event in pygame.event.get():
            
            if event.type == pygame.QUIT:
                Services.Program.Stop()
            
            if event.type == pygame.WINDOWRESIZED:
                Services.Display.UpdateScreenSize()

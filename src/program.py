import pygame
import sys
import src.display as display
import src.event as event
from typing import Final

class Program:
    '''Главный класс программы'''
    
    Clock: Final[pygame.time.Clock] = pygame.time.Clock()
    
    @staticmethod
    def start() -> None:
        '''Запуск программы'''
        
        pygame.init()
        
        while True:
            
            event.Event.main()
            display.Display.main()
            Program.Clock.tick(display.Display.MaxFPS)
            display.Display.calculate_speed()
        
    @staticmethod    
    def stop() -> None:
        '''Полная остановка программы'''
        pygame.quit()
        sys.exit()
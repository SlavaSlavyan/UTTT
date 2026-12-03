import pygame
import sys
import src.display as display
import src.event as event
import util.sceneManager as sceneManager
from typing import Final

class Program:
    '''Главный класс программы'''
    
    Clock: Final[pygame.time.Clock] = pygame.time.Clock()
    debug_mode: bool = True
    
    @staticmethod
    def start() -> None:
        '''Запуск программы'''
        
        print("Программа запущенна")
        
        pygame.init()
        sceneManager.SceneManager.load_scene("TestScene")
        
        while True:
            
            event.Event.main()
            display.Display.main()
            Program.Clock.tick(display.Display.MaxFPS)
        
    @staticmethod    
    def stop() -> None:
        '''Полная остановка программы'''
        pygame.quit()
        sys.exit()
import pygame
import sys
from .services import Services
from .constants import *
from util import Clock
from util.services import Services as Util

class Program:
    '''Главный класс программы'''
    
    __accumulator: float = 0.0
    
    @staticmethod
    def Start() -> None:
        '''Запуск программы'''
        
        print("Программа запущенна")
        
        pygame.init()
        
        Util.SceneHandler.LoadScene("Game")
        
        while True:
            Program.__main()
            
    
    @staticmethod
    def __main() -> None:
        '''Тик главного цикла'''
        
        delta: float = Clock.tick(FRAME_RATE) / 1000.0
        delta = min(delta, 0.25)
        
        Program.__accumulator += delta
        
        while Program.__accumulator >= TICK_TIME:
            Services.Event.Main()
            Program.__accumulator -= TICK_TIME
        
        Services.Display.Main()
        
    
    @staticmethod
    def Stop() -> None:
        '''Остановка программы'''
        
        print("Программа остановлена")
        
        pygame.quit()
        sys.exit()
import pygame
import sys
import display
import event

class Program:
    '''Главный класс программы'''
    
    @staticmethod
    def main() -> None:
        '''Запуск программы'''
        print("Program started.")
        
        pygame.init()
        
        while True:
            
            event.Event.main()
            display.Display.main()
        
    @staticmethod    
    def stop() -> None:
        '''Полная остановка программы'''
        
        print("Program ended.")
        pygame.quit()
        sys.exit()
        
if __name__ == "__main__":
    Program.main()
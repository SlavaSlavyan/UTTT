import pygame
import sys
import display
import event

class Program:
    
    @staticmethod
    def main() -> None:
        print("Program started.")
        
        pygame.init()
        
        while True:
            
            event.Event.main()
            display.Display.main()
        
    @staticmethod    
    def stop() -> None:
        print("Program ended.")
        pygame.quit()
        sys.exit()
        
if __name__ == "__main__":
    Program.main()
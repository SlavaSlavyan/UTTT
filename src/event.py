import pygame
import src.program as program

class Event:
    
    @staticmethod
    def main() -> None:
        for event in pygame.event.get():
            
            if event.type == pygame.QUIT:
                program.Program.stop()
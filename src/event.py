import pygame
import src.program as program

class Event:
    
    @staticmethod
    def main():
        for event in pygame.event.get():
            
            if event.type == pygame.QUIT:
                program.Program.stop()
import pygame
import main

class Event:
    
    @staticmethod
    def main():
        for event in pygame.event.get():
            
            if event.type == pygame.QUIT:
                main.Program.stop()
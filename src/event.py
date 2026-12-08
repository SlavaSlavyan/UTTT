import pygame
import src.program as program
import src.display as display
import util.sceneManager as sceneManager

class Event:
    
    @staticmethod
    def main() -> None:
        for event in pygame.event.get():
            
            if event.type == pygame.QUIT:
                program.Program.stop()
                
            if event.type == pygame.VIDEORESIZE:
                display.Display.calculate_zoom(display.Display.Screen)
                sceneManager.SceneManager.LoadedScene.resize()
                
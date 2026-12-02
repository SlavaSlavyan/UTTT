import pygame
import src.program as program
import util.sceneManager as sceneManager

class Event:
    
    @staticmethod
    def main() -> None:
        for event in pygame.event.get():
            
            if event.type == pygame.QUIT:
                program.Program.stop()
                
            if event.type == pygame.VIDEORESIZE:
                sceneManager.SceneManager.LoadedScene.resize()
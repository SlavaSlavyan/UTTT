import pygame
import src.display as display
import src.program as program
from util.scene import Scene

class BaseScene(Scene):
    
    def __init__(self) -> None:
        super().__init__()
    
    def display(self) -> None:
        
        display.Display.Screen.fill((0, 0, 255)) 
        display.Display.Screen.blit(pygame.font.SysFont(None, 12).render(str(round(display.Display.Speed, 2)), True, (255, 255, 255)), (0, 0))
        display.Display.Screen.blit(pygame.font.SysFont(None, 12).render(str(round(program.Program.Clock.get_fps(), 2)), True, (255, 255, 255)), (0, 10))
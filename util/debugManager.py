import pygame
import src.constants as constants
import src.program as program
import src.display as display
import util.sceneManager as sceneManager
from typing import Final
from collections.abc import Callable

REGISTERED_VARIABLES: list[tuple[str, Callable[[], object]]] = [
    ("Loaded Scene", lambda: sceneManager.SceneManager.LoadedScene),
    ("FPS", lambda: round(program.Program.Clock.get_fps())),
    ("Max FPS", lambda: round(display.Display.MaxFPS)),
    ("Animation speed", lambda: round(display.Display.Speed, 2)),
    ("Screen size", lambda: display.Display.Screen.get_size()),
]

class DebugManager():
    
    @staticmethod
    def display() -> None:
        
        assets: list[pygame.Surface] = []
        size: list[int] = [0, 0]
        
        for line in REGISTERED_VARIABLES:
            
            assets.append(DebugManager.create_line(line))
            if assets[-1].get_width() > size[0]:
                size[0] = assets[-1].get_width()
            
            size[1] += assets[-1].get_height()
            
        if len(assets):
            surface: pygame.Surface = pygame.Surface(size, pygame.SRCALPHA)
            
            y: int = 0
            
            for asset in assets:
                surface.blit(asset, (0, y))
                y += asset.get_height()
                
            display.Display.Screen.blit(surface, constants.DEBUG_TEXT_POS)

    @staticmethod
    def load_debug_font() -> tuple[pygame.font.Font, bool]:
        
        font: pygame.font.Font
        antialias: bool = False
        
        try:
            font = pygame.font.Font(constants.DEBUG_FONT_PATH, 15)
        
        except Exception as error:
            font = pygame.font.Font(None, 15)
            antialias = True
            print("[ERROR] Cannot load font for debug\n" + str(error))
            
        return font, antialias
    
    @staticmethod
    def create_line(line: tuple[str, Callable[[], object]]) -> pygame.Surface:
        
        variable: str
        
        try: 
            variable = str(line[1]())
        except:
            variable = "UNKNOWN"
        
        return DebugManager.debug_font.render(f"{line[0]}: {variable}", DebugManager.antialias, DebugManager.debug_color)
    
    pygame.font.init()
    
    debug_font: Final[pygame.font.Font] = load_debug_font()[0]
    antialias: Final[bool] = load_debug_font()[1]
    debug_color: Final[tuple[int, int, int]] = constants.BASE_PALETTE["GLOBAL"]["debug_text"]
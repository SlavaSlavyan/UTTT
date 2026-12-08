import pygame
import scenes.Game.assets as assets
import scenes.Game.animation as animation
from util.scene import Scene
from collections.abc import Callable

class Game(Scene):
    
    def __init__(self, initPalette: dict[str, tuple[int, int, int]]) -> None:
        super().__init__(initPalette)
        self.STATIC_BG_COLOR = self.PALETTE["back_ground"]
        self.INFO: str = "Game scene"
        self.assets: list[pygame.Surface] = []
        
        new_registered_variables: list[tuple[str, Callable[[], object]]] = [
            ("Loaded assets", lambda: len(self.assets))
        ]
        
        for var in new_registered_variables:
            self.REGISTERED_VARIABLES.append(var)
    
    def display(self) -> None:
        super().display()
        animation.Animation.main(self)
    
    def resize(self) -> None:
        super().resize()
        self.assets.clear()
        
        self.assets.append(assets.back_panel())
    
    def debug_mode(self) -> None:
        return super().debug_mode()
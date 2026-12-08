import src.display as display
from util.scene import Scene

class Game(Scene):
    
    def __init__(self) -> None:
        super().__init__()
        self.Palette: dict[str, tuple[int, int, int]] = display.Display.Palette["Game"]
        self.STATIC_BG_COLOR = self.Palette["back_ground"]
        self.INFO: str = "Game scene"
    
    def display(self) -> None:
        return super().display()
    
    def resize(self) -> None:
        return super().resize()
    
    def debug_mode(self) -> None:
        return super().debug_mode()
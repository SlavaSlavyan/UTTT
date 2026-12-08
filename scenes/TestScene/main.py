import scenes.TestScene.display as display
from util.scene import Scene

class TestScene(Scene):
    
    def __init__(self) -> None:
        super().__init__()
        self.STATIC_BG_COLOR = (0, 0, 0)
        self.INFO = "Test Scene. Just testing output :P"
    
    def display(self) -> None:
        
        super().display()
        display.Display.main()
    
    def resize(self) -> None:
        
        super().resize()
        display.Display.resize()
        
    def debug_mode(self) -> None:
        return super().debug_mode()
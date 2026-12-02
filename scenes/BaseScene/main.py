import scenes.BaseScene.display as display
from util.scene import Scene

class BaseScene(Scene):
    
    def __init__(self) -> None:
        self.STATIC_BG_COLOR = (0, 0, 0)
    
    def display(self) -> None:
        
        super().display()
        display.Display.main()
    
    def resize(self) -> None:
        
        super().resize()
        display.Display.resize()
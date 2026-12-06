from util.scene import Scene

class Game(Scene):
    
    def __init__(self) -> None:
        super().__init__()
        self.INFO: str = "Game scene"
    
    def display(self) -> None:
        return super().display()
    
    def resize(self) -> None:
        return super().resize()
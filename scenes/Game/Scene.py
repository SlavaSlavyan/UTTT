from util.scene import Scene as SceneTemplate

class Scene(SceneTemplate):
    '''Основной класс игры'''
    
    def __init__(self, initPalette: dict[str, tuple[int, int, int]]) -> None:
        super().__init__(initPalette)
        self.NAME = "Game"
        self.STATIC_BG_COLOR = self.PALETTE["back_ground"]
        
    def Display(self) -> None:
        return super().Display()
    
    def Resize(self) -> None:
        return super().Resize()
    
    def Logic(self) -> None:
        return super().Logic()
    
    def DisplayDebug(self) -> None:
         return super().DisplayDebug()
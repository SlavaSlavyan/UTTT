from .assets import Assets
from util.scene import Scene as SceneTemplate
from src.services import Services

class Scene(SceneTemplate):
    '''Основной класс игры'''
    
    def __init__(self, initPalette: dict[str, tuple[int, int, int]]) -> None:
        super().__init__(initPalette)
        self.NAME = "Game"
        self.STATIC_BG_COLOR = self.PALETTE["back_ground"]
        
    def Display(self) -> None:
        super().Display()
        
        Services.Display.GetScreen().blit(self.assets[0], self.assets[0].get_rect(center = Services.Display.GetScreen().get_rect().center))
    
    def Resize(self) -> None:
        super().Resize()
        self.assets.append(Assets.BackPanel(1, self.PALETTE["back_panel"]))
    
    def Logic(self) -> None:
        return super().Logic()
    
    def DisplayDebug(self) -> None:
        return super().DisplayDebug()
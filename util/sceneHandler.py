from .scene import Scene
from src.services import Services
from scenes import Game

REGISTERED_SCENES: dict[str, type[Scene]] = {
    "Game": Game
}

class SceneHandler:
    '''Класс загрузки сцен'''
    
    @staticmethod
    def LoadScene(sceneId: str) -> None:
        '''Загрузить сцену'''
        
        if sceneId not in REGISTERED_SCENES:
            raise KeyError(f"Сцена `{sceneId}` не зарегистрирована или её не существует")
        
        SceneHandler.__sceneBuffer = REGISTERED_SCENES[sceneId](Services.Display.GetPalette()[sceneId])
        SceneHandler.__sceneBuffer.Resize()
        
    __sceneBuffer: Scene
    
    @staticmethod
    def GetScene() -> Scene:
        '''Получить загруженную сцену'''
        return SceneHandler.__sceneBuffer
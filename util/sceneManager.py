from util.scene import Scene
import scenes.TestScene.main as TestScene
import scenes.Game.main as Game

REGISTERED_SCENES: dict[str, type[Scene]] = {
    "TestScene": TestScene.TestScene,
    "Game": Game.Game
}
    
class _SceneManagerMeta(type):

    _loadedScene: Scene

    @property
    def LoadedScene(cls) -> Scene:
        return cls._loadedScene
    
    @LoadedScene.setter
    def LoadedScene(cls) -> None:
        raise AssertionError("Значение `SceneManager.LoadedScene` нельзя изменять")
    
    @classmethod
    def load_scene(cls, scene_id: str) -> None:
        '''Загрузить новую сцену'''
        
        if scene_id not in REGISTERED_SCENES:
            raise KeyError(f"Сцена `{scene_id}` не зарегистрирована или её не существует")
        
        cls._loadedScene = REGISTERED_SCENES[scene_id]()
        cls._loadedScene.resize()
        

class SceneManager(metaclass = _SceneManagerMeta):
    pass
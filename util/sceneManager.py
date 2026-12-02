from util.scene import Scene
import scenes.BaseScene.main as BaseScene

REGISTERED_SCENES: dict[str, type[Scene]] = {
    "BaseScene": BaseScene.BaseScene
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
    
SceneManager.load_scene("BaseScene")
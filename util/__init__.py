from .clock import Clock
from .debug import Debug
from .scene import Scene
from .sceneHandler import SceneHandler
from .services import Services

Services.Debug = Debug
Services.SceneHandler = SceneHandler

__all__ = [
    "Clock",
    "Debug",
    "Scene",
    "SceneHandler",
    "Services"
]
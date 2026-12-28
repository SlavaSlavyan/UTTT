from .clock import Clock
from .debug import Debug
from .scene import Scene
from .sceneHandler import SceneHandler
from .validation import Validation
from .services import Services

Services.Debug = Debug
Services.SceneHandler = SceneHandler
Services.Validation = Validation

__all__ = [
    "Clock",
    "Debug",
    "Scene",
    "SceneHandler",
    "Validation",
    "Services"
]
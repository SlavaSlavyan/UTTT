from .clock import Clock
from .debug import Debug
from .scene import Scene
from .services import Services

Services.Debug = Debug

__all__ = [
    "Clock",
    "Debug",
    "Scene",
    "Services"
]
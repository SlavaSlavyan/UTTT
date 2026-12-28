from __future__ import annotations
from typing import TYPE_CHECKING, ClassVar

if TYPE_CHECKING:
    from .debug import Debug
    from .sceneHandler import SceneHandler
    

class Services:
    '''Глобальный реестр классов'''
    
    Debug: ClassVar[type[Debug]]
    SceneHandler: ClassVar[type[SceneHandler]]
from __future__ import annotations
from typing import TYPE_CHECKING, ClassVar

if TYPE_CHECKING:
    from .program import Program
    from .event import Event
    from .display import Display
    

class Services:
    '''Глобальный реестр классов'''
    
    Program: ClassVar[type[Program]]
    Event:   ClassVar[type[Event]]
    Display: ClassVar[type[Display]]
from abc import ABC, abstractmethod
import src.display as display

class Scene(ABC):
    '''Пример сцены'''
    
    @abstractmethod
    def __init__(self) -> None:
        self.STATIC_BG_COLOR: tuple[int, int, int] = (0, 0, 255)
        self.INFO: str = "Scene"
        
    @abstractmethod
    def __str__(self) -> str:
        return self.INFO
    
    @abstractmethod
    def display(self) -> None:
        '''Визуальный вывод сцены'''
        display.Display.Screen.fill(self.STATIC_BG_COLOR)
        
    @abstractmethod
    def resize(self) -> None:
        '''Изменение размера окна'''
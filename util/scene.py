from abc import ABC, abstractmethod

class Scene(ABC):
    '''Пример сцены'''
    
    @abstractmethod
    def __init__(self) -> None:
        pass
    
    @abstractmethod
    def display(self) -> None:
        '''Визуальный вывод сцены'''
        pass
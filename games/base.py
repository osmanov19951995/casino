from abc import ABC, abstractmethod

class Game(ABC):
    name: str = ""

    @abstractmethod
    def play(self, storage):
        pass
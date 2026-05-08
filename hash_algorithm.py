from abc import ABC, abstractmethod


class HashAlgorithm(ABC):
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def hash(self, text: str) -> str:
        pass
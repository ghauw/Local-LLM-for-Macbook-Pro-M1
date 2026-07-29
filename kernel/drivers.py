from abc import ABC, abstractmethod

class Driver(ABC):

    @abstractmethod
    def generate(self, prompt, **kwargs):
        ...

class OllamaDriver(Driver):

    def generate(self, prompt, **kwargs):
        raise NotImplementedError("Coming next milestone")

from abc import ABC, abstractmethod

class EntidadSistema(ABC):
    @abstractmethod
    def descripcion(self):
        pass

from abc import abstractmethod, ABC

class ComposantVentes(ABC):
    @abstractmethod
    def calculer_prix(self) -> float:
        pass

    @abstractmethod
    def afficher(self, indent: int = 0) -> None:
        pass



from abc import ABC, abstractmethod
import pandas as pd

class BaseLoader(ABC):
    """Contrato rigoroso para todas as classes de carga."""
    
    @abstractmethod
    def load(self, df: pd.DataFrame) -> None:
        """
        Recebe um DataFrame finalizado e realiza a inserção no destino.
        Não deve retornar dados, apenas executar a ação.
        """
        pass
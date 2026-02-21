from abc import ABC, abstractmethod
import pandas as pd

class BaseTransformer(ABC):
    """Contrato rigoroso para todas as classes de transformação."""
    
    @abstractmethod
    def transform(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Recebe um DataFrame bruto, aplica as regras de negócio
        e retorna um DataFrame transformado.
        """
        pass
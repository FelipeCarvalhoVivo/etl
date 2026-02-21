from abc import ABC, abstractmethod
import pandas as pd

class BaseExtractor(ABC):
    @abstractmethod
    def extract(self) -> pd.DataFrame:
        """Método obrigatório: deve retornar um DataFrame do Pandas"""
        pass
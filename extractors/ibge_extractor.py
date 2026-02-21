import requests
import pandas as pd
from interfaces.base_extractor import BaseExtractor

class IBGEEstadosExtractor(BaseExtractor):
    def __init__(self):
        self.url = "https://servicodados.ibge.gov.br/api/v1/localidades/estados"

    def extract(self) -> pd.DataFrame:
        print("📡 Extraindo dados do IBGE via API...")
        response = requests.get(self.url)
        response.raise_for_status()
        
        # Apenas extrai, a limpeza fica para o Transformer
        return pd.json_normalize(response.json())
import pandas as pd
from sqlalchemy.engine import Engine
from typing import Iterator
from interfaces.base_extractor import BaseExtractor

class SQLExtractor(BaseExtractor):
    def __init__(self, engine: Engine, query: str, chunksize: int = 50000):
        """
        engine: Conexão com o banco de origem.
        query: A consulta SQL a ser executada.
        chunksize: Quantidade de linhas por lote (ajuste conforme sua memória).
        """
        self.engine = engine
        self.query = query
        self.chunksize = chunksize

    def extract(self) -> Iterator[pd.DataFrame]:
        print(f"📡 Iniciando extração da query em lotes de {self.chunksize} linhas...")
        
        # O pulo do gato: adicionar 'chunksize' faz o Pandas retornar um gerador
        # Ele não traz tudo para a RAM, ele mantém um cursor aberto no banco.
        gerador_de_lotes = pd.read_sql(
            sql=self.query, 
            con=self.engine, 
            chunksize=self.chunksize
        )
        
        return gerador_de_lotes
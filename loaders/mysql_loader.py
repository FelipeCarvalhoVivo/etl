import pandas as pd
from sqlalchemy.engine import Engine
from interfaces.base_loader import BaseLoader

class SQLLoader(BaseLoader):
    def __init__(self, engine: Engine, table_name: str, if_exists: str = 'replace'):
        """
        engine: A conexão fornecida pelo DatabaseConnector
        table_name: Nome da tabela de destino
        if_exists: Comportamento se a tabela já existir ('fail', 'replace', 'append')
        """
        self.engine = engine
        self.table_name = table_name
        self.if_exists = if_exists

    def load(self, df: pd.DataFrame) -> None:
        print(f"💾 Carregando {len(df)} registros na tabela '{self.table_name}'...")
        
        try:
            # O Pandas resolve a tipagem e a inserção automaticamente via SQLAlchemy
            df.to_sql(
                name=self.table_name, 
                con=self.engine, 
                if_exists=self.if_exists, 
                index=False
            )
            print("✅ Carga finalizada com sucesso!")
        except Exception as e:
            print(f"❌ Erro durante a carga no banco de dados: {e}")
            raise e
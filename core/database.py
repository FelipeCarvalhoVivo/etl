import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.engine import Engine

class DatabaseConnector:
    """Gerencia conexões para múltiplos SGBDs usando SQLAlchemy."""
    
    # Dicionário que mapeia o tipo de banco para o driver do SQLAlchemy
    _DRIVERS = {
        "mysql": "mysql+pymysql",
        "postgres": "postgresql+psycopg2",
        "sqlserver": "mssql+pyodbc", 
        "oracle": "oracle+cx_oracle" 
    }

    def __init__(self, env_prefix: str = ""):
            """
            env_prefix: O prefixo usado no .env (ex: 'MYSQL', 'ERP').
            Se vazio, busca pelas variáveis genéricas (DB_TYPE, DB_USER...).
            """
            load_dotenv()
            
            # Salvando o prefixo na classe para podermos usar nas mensagens de erro
            self._prefix = env_prefix
            
            # Formata o prefixo para buscar no .env (ex: "MYSQL_")
            prefix_str = f"{env_prefix.upper()}_" if env_prefix else ""
            
            self._db_type = os.getenv(f"{prefix_str}DB_TYPE", "mysql").lower()
            self._user = os.getenv(f"{prefix_str}DB_USER")
            self._password = os.getenv(f"{prefix_str}DB_PASSWORD")
            self._host = os.getenv(f"{prefix_str}DB_HOST")
            self._port = os.getenv(f"{prefix_str}DB_PORT")
            self._database = os.getenv(f"{prefix_str}DB_NAME")
            
            self._engine = None
    def _build_uri(self) -> str:
        """Monta a URI de acordo com o dialeto do banco de dados."""
        # Validação de segurança
        if not all([self._user, self._password, self._host, self._port, self._database]):
            raise ValueError(f"Faltam variáveis de ambiente para o prefixo '{self._prefix}'!")
            
        if self._db_type not in self._DRIVERS:
            raise ValueError(f"Banco '{self._db_type}' não suportado. Use: {list(self._DRIVERS.keys())}")
        
        driver = self._DRIVERS[self._db_type]
        
        # Monta a string no padrão SQLAlchemy
        return f"{driver}://{self._user}:{self._password}@{self._host}:{self._port}/{self._database}"

    def get_engine(self) -> Engine:
        """Retorna a engine do SQLAlchemy correspondente."""
        if self._engine is None:
            uri = self._build_uri()
            self._engine = create_engine(uri)
            print(f"🔌 Conectado ao {self._db_type.upper()}: {self._database} em {self._host}:{self._port}")
            
        return self._engine
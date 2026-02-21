import pandas as pd
from interfaces.base_transformer import BaseTransformer

class IBGEPadronizacaoTransformer(BaseTransformer):
    def transform(self, df: pd.DataFrame) -> pd.DataFrame:
        print("⚙️ Iniciando transformação dos dados do IBGE...")
        
        # Cria uma cópia para não alterar o DataFrame original por referência
        df_transformado = df.copy()
        
        # Regra 1: Padronizar nomes dos estados e regiões para MAIÚSCULAS
        df_transformado['nome_estado'] = df_transformado['nome_estado'].str.upper()
        df_transformado['regiao'] = df_transformado['regiao'].str.upper()
        
        # Regra 2: Garantir que o ID é numérico (inteiro)
        df_transformado['id_estado'] = pd.to_numeric(df_transformado['id_estado'], errors='coerce').fillna(0).astype(int)
        
        print(f"✔️ Transformação concluída. {len(df_transformado)} linhas processadas.")
        return df_transformado
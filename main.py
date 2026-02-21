from core.database import DatabaseConnector
from extractors.sql_extractor import SQLExtractor
from loaders.mysql_loader import SQLLoader

class ETLPipelineEmLotes:
    def __init__(self, extractor, loader, transformer=None):
        self.extractor = extractor
        self.transformer = transformer
        self.loader = loader

    def run(self):
        print("🚀 Iniciando Pipeline em Lotes...")
        
        # A extração agora retorna um iterador
        lotes = self.extractor.extract()
        
        for numero_lote, chunk_df in enumerate(lotes, start=1):
            print(f"\n🔄 Processando Lote {numero_lote} ({len(chunk_df)} linhas)...")
            
            # 1. Transformação (ocorre lote a lote)
            if self.transformer:
                chunk_df = self.transformer.transform(chunk_df)
                
            # 2. Lógica de Carga Segura
            if numero_lote == 1:
                # O primeiro lote recria a tabela no destino
                self.loader.if_exists = 'replace'
            else:
                # Os lotes seguintes apenas adicionam os dados
                self.loader.if_exists = 'append'
                
            # 3. Carga do lote atual
            self.loader.load(chunk_df)
            
        print("\n✅ Pipeline massivo executado com sucesso!")

if __name__ == "__main__":
    # Vamos simular que a ORIGEM e o DESTINO são o nosso banco local para testar,
    # mas em produção seriam instâncias diferentes do DatabaseConnector.
    
    db_connector = DatabaseConnector(env_prefix="MYSQL")
    engine_origem = db_connector.get_engine()
    engine_destino = db_connector.get_engine()
    
    # 1. Extrator configurado para pegar dados do sklearn que subimos antes,
    # dividindo artificialmente em lotes de 50 linhas para forçar o teste.
    query_origem = "SELECT * FROM tb_california_housing"
    extrator_sql = SQLExtractor(engine=engine_origem, query=query_origem, chunksize=50)
    
    # 2. Loader configurado para jogar numa nova tabela
    loader_sql = SQLLoader(engine=engine_destino, table_name='tb_housing_processada')
    
    # 3. Orquestração
    pipeline_lotes = ETLPipelineEmLotes(
        extractor=extrator_sql, 
        loader=loader_sql
    )
    
    pipeline_lotes.run()
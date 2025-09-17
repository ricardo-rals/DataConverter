#!/usr/bin/env python3
"""
Script para converter arquivos CSV para SQL
"""

import pandas as pd
import os
import glob
import logging
from datetime import datetime
from typing import List, Dict, Any
from config.config import DATABASE_CONFIG, PROCESSING_CONFIG, LOGGING_CONFIG

logging.basicConfig(
    level=getattr(logging, LOGGING_CONFIG['level']),
    format=LOGGING_CONFIG['format'],
    handlers=[
        logging.FileHandler(LOGGING_CONFIG['file']),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

class CSVToSQLConverter:
    def __init__(self, csv_dir: str = None):
        """
        Inicializa o conversor
        
        Args:
            csv_dir: Diretório contendo os arquivos CSV (opcional, usa config se não fornecido)
        """
        self.csv_dir = csv_dir or PROCESSING_CONFIG['base_csv_directory']
        self.db_config = DATABASE_CONFIG
        self.output_dir = PROCESSING_CONFIG['output_directory']
        self.batch_size = PROCESSING_CONFIG['batch_size']
        
    def analyze_csv_structure(self, sample_file: str) -> Dict[str, Any]:
        """
        Analisa a estrutura de um arquivo CSV para determinar o schema
        
        Args:
            sample_file: Caminho para um arquivo CSV de exemplo
            
        Returns:
            Dicionário com informações do schema
        """
        try:
            # Ler apenas as primeiras linhas para análise
            df = pd.read_csv(sample_file, nrows=100)
            
            schema_info = {
                'columns': list(df.columns),
                'dtypes': df.dtypes.to_dict(),
                'shape': df.shape,
                'sample_data': df.head(3).to_dict('records')
            }
            
            logger.info(f"Schema analisado: {len(schema_info['columns'])} colunas")
            logger.info(f"Colunas: {schema_info['columns']}")
            
            return schema_info
            
        except Exception as e:
            logger.error(f"Erro ao analisar arquivo CSV {sample_file}: {e}")
            return {}
    
    def get_csv_directories(self) -> List[Dict[str, str]]:
        """
        Retorna lista de diretórios contendo arquivos CSV
        
        Returns:
            Lista de dicionários com informações dos diretórios
        """
        directories = []
        
        if not os.path.exists(self.csv_dir):
            logger.error(f"Diretório base {self.csv_dir} não encontrado")
            return directories
        
        # Buscar todos os subdiretórios em csv/
        for item in os.listdir(self.csv_dir):
            item_path = os.path.join(self.csv_dir, item)
            if os.path.isdir(item_path):
                # Verificar se contém arquivos CSV
                csv_files = glob.glob(os.path.join(item_path, "*.csv"))
                if csv_files:
                    table_name = item.lower().replace('-', '_').replace(' ', '_')
                    directories.append({
                        'path': item_path,
                        'table_name': table_name,
                        'original_name': item,
                        'file_count': len(csv_files)
                    })
                    logger.info(f"Diretório encontrado: {item} -> Tabela: {table_name} ({len(csv_files)} arquivos)")
            else:
                # Se for um arquivo CSV diretamente no diretório base
                if item.endswith('.csv'):
                    table_name = item.replace('.csv', '').lower().replace('-', '_').replace(' ', '_')
                    directories.append({
                        'path': self.csv_dir,
                        'table_name': table_name,
                        'original_name': item.replace('.csv', ''),
                        'file_count': 1,
                        'single_file': item
                    })
                    logger.info(f"Arquivo CSV encontrado: {item} -> Tabela: {table_name}")
        
        return directories
    
    def create_table_sql(self, table_name: str, schema_info: Dict[str, Any]) -> str:
        """
        Gera SQL para criação da tabela baseado no schema do CSV
        
        Args:
            table_name: Nome da tabela
            schema_info: Informações do schema
            
        Returns:
            String SQL para criação da tabela
        """
        columns = []
        
        for col, dtype in schema_info['dtypes'].items():
            # Mapear tipos pandas para PostgreSQL
            if dtype == 'object':
                sql_type = 'TEXT'
            elif 'int' in str(dtype):
                sql_type = 'BIGINT'
            elif 'float' in str(dtype):
                sql_type = 'DOUBLE PRECISION'
            elif 'bool' in str(dtype):
                sql_type = 'BOOLEAN'
            elif 'datetime' in str(dtype):
                sql_type = 'TIMESTAMP'
            else:
                sql_type = 'TEXT'
            
            # Escapar nome da coluna se necessário
            col_name = f'"{col}"' if ' ' in col or '-' in col else col
            columns.append(f"{col_name} {sql_type}")
        
        create_sql = f"""
        CREATE TABLE IF NOT EXISTS {table_name} (
            id SERIAL PRIMARY KEY,
            {', '.join(columns)},
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
        """
        
        return create_sql
    
    def check_existing_files(self, output_dir_table: str, table_name: str) -> bool:
        """
        Verifica se já existem arquivos SQL para esta tabela
        
        Args:
            output_dir_table: Diretório da tabela
            table_name: Nome da tabela
            
        Returns:
            True se deve continuar, False se deve pular
        """
        if not os.path.exists(output_dir_table):
            return True
        
        # Verificar se existem arquivos SQL
        create_files = glob.glob(os.path.join(output_dir_table, f"{table_name}_create_table.sql"))
        insert_files = glob.glob(os.path.join(output_dir_table, f"{table_name}_insert_data_part_*.sql"))
        
        if create_files or insert_files:
            print(f"\n[AVISO] Arquivos SQL já existem para a tabela '{table_name}'")
            print("   Arquivos encontrados:")
            for file in create_files + insert_files:
                print(f"   - {os.path.basename(file)}")
            
            while True:
                choice = input("\n   O que deseja fazer?\n   1. Sobrescrever arquivos existentes\n   2. Pular esta tabela\n   3. Cancelar tudo\n   Escolha (1-3): ").strip()
                
                if choice == "1":
                    print(f"   [OK] Sobrescrevendo arquivos para {table_name}")
                    return True
                elif choice == "2":
                    print(f"   [PULAR] Pulando tabela {table_name}")
                    return False
                elif choice == "3":
                    print("   [CANCELAR] Operação cancelada")
                    return False
                else:
                    print("   [ERRO] Opção inválida!")
        
        return True

    def generate_sql_files(self, table_name: str, csv_file: str = None) -> bool:
        """
        Gera arquivos SQL com os dados dos CSV
        
        Args:
            table_name: Nome da tabela
            csv_file: Arquivo CSV específico (opcional)
            
        Returns:
            True se sucesso, False caso contrário
        """
        try:
            # Garante que o nome do diretório de saída seja baseado no nome da tabela
            output_dir_table = os.path.join(self.output_dir, table_name)
            os.makedirs(output_dir_table, exist_ok=True)
            
            # Verificar arquivos existentes
            if not self.check_existing_files(output_dir_table, table_name):
                return True  # Pular esta tabela
            
            if csv_file:
                csv_files = [csv_file]
            else:
                csv_files = glob.glob(os.path.join(self.csv_dir, "*.csv"))
            
            if not csv_files:
                return False
            
            # Analisar estrutura
            schema_info = self.analyze_csv_structure(csv_files[0])
            if not schema_info:
                return False
            
            # Gerar SQL de criação da tabela
            create_sql = self.create_table_sql(table_name, schema_info)
            
            # Nome do arquivo de criação da tabela com timestamp
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            create_file_name = f"{table_name}_create_table_{timestamp}.sql"
            with open(os.path.join(output_dir_table, create_file_name), 'w', encoding='utf-8') as f:
                f.write(create_sql)
            
            # Gerar SQL de inserção para cada arquivo
            for i, file_path in enumerate(csv_files):
                logger.info(f"Gerando SQL para arquivo {i+1}/{len(csv_files)}")
                
                df = pd.read_csv(file_path)
                
                # Nome do arquivo de inserção de dados com timestamp
                insert_file_name = f"{table_name}_insert_data_part_{i+1:03d}_{timestamp}.sql"
                sql_file = os.path.join(output_dir_table, insert_file_name)
                
                with open(sql_file, 'w', encoding='utf-8') as f:
                    f.write("-- Dados do arquivo: " + os.path.basename(file_path) + "\n\n")
                    
                    # Processar em lotes menores para arquivos grandes
                    for start_idx in range(0, len(df), self.batch_size):
                        end_idx = min(start_idx + self.batch_size, len(df))
                        batch_df = df.iloc[start_idx:end_idx]
                        
                        # Gerar INSERT statements
                        for _, row in batch_df.iterrows():
                            values = []
                            for col in df.columns:
                                value = row[col]
                                if pd.isna(value):
                                    values.append('NULL')
                                elif isinstance(value, str):
                                    escaped_value = value.replace("'", "''")
                                    values.append(f"'{escaped_value}'")
                                else:
                                    values.append(str(value))
                            
                            col_names = [f'"{col}"' if ' ' in col or '-' in col else col for col in df.columns]
                            insert_sql = f"INSERT INTO {table_name} ({', '.join(col_names)}) VALUES ({', '.join(values)});\n"
                            f.write(insert_sql)
            
            logger.info(f"Arquivos SQL gerados em: {output_dir_table}")
            return True
            
        except Exception as e:
            logger.error(f"Erro ao gerar arquivos SQL: {e}")
            return False
    
    def process_all_directories(self) -> Dict[str, bool]:
        """
        Processa todos os diretórios CSV automaticamente
        
        Returns:
            Dicionário com resultados de cada diretório
        """
        results = {}
        
        # Obter todos os diretórios CSV
        directories = self.get_csv_directories()
        
        if not directories:
            logger.error("Nenhum diretório CSV encontrado")
            return results
        
        logger.info(f"Processando {len(directories)} diretórios CSV...")
        
        for dir_info in directories:
            table_name = dir_info['table_name']
            dir_path = dir_info['path']
            original_name = dir_info['original_name']
            file_count = dir_info['file_count']
            
            logger.info(f"\n--- Processando diretório '{original_name}' (Tabela: '{table_name}') ---")
            logger.info(f"Arquivos encontrados: {file_count}")
            
            # Criar novo conversor para este diretório
            converter = CSVToSQLConverter(dir_path)
            
            logger.info("Gerando arquivos SQL...")
            csv_file = dir_info.get('single_file')
            if csv_file:
                csv_file = os.path.join(dir_path, csv_file)
            if not converter.generate_sql_files(table_name, csv_file):
                logger.error(f"Erro ao gerar SQL para {table_name}")
                results[table_name] = False
            else:
                logger.info(f"[OK] Arquivos SQL gerados para {table_name}")
                results[table_name] = True
        
        return results


def main():
    """Função principal"""
    print("=== Conversor CSV para SQL ===")
    
    converter = CSVToSQLConverter()
    results = converter.process_all_directories()
    
    print("\nResultados:")
    for table_name, success in results.items():
        status = "✓" if success else "✗"
        print(f"  {status} {table_name}")


if __name__ == "__main__":
    main()
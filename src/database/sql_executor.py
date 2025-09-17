#!/usr/bin/env python3
"""
Script para executar arquivos SQL gerados
"""

import os
import glob
import shutil
import psycopg2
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

class SQLExecutor:
    def __init__(self, sql_output_dir: str = None):
        """
        Inicializa o executor SQL
        
        Args:
            sql_output_dir: Diretório contendo os arquivos SQL (opcional, usa config se não fornecido)
        """
        self.db_config = DATABASE_CONFIG
        self.sql_output_dir = sql_output_dir or PROCESSING_CONFIG['output_directory']
        self.processed_dir = "sql_processed"
        self.connection = None
        
        # Criar diretório de processados se não existir
        os.makedirs(self.processed_dir, exist_ok=True)
        
    def connect_database(self):
        """Conecta ao banco PostgreSQL"""
        try:
            self.connection = psycopg2.connect(**self.db_config)
            logger.info("Conexão com PostgreSQL estabelecida com sucesso")
            return True
        except Exception as e:
            logger.error(f"Erro ao conectar com PostgreSQL: {e}")
            return False
    
    def disconnect_database(self):
        """Desconecta do banco"""
        if self.connection:
            self.connection.close()
            logger.info("Conexão com PostgreSQL encerrada")
    
    def get_sql_files(self) -> List[Dict[str, str]]:
        """
        Retorna lista de arquivos SQL organizados por tabela
        
        Returns:
            Lista de dicionários com informações dos arquivos SQL
        """
        sql_files = []
        
        if not os.path.exists(self.sql_output_dir):
            logger.warning(f"Diretório {self.sql_output_dir} não encontrado")
            return sql_files
        
        # Buscar todos os diretórios de tabelas
        for table_dir in os.listdir(self.sql_output_dir):
            table_path = os.path.join(self.sql_output_dir, table_dir)
            if os.path.isdir(table_path):
                # Buscar arquivos SQL neste diretório
                create_files = glob.glob(os.path.join(table_path, "*_create_table.sql"))
                insert_files = glob.glob(os.path.join(table_path, "*_insert_data_part_*.sql"))
                
                if create_files or insert_files:
                    sql_files.append({
                        'table_name': table_dir,
                        'table_path': table_path,
                        'create_files': create_files,
                        'insert_files': sorted(insert_files)
                    })
                    logger.info(f"Tabela encontrada: {table_dir} ({len(create_files)} create, {len(insert_files)} insert)")
        
        return sql_files
    
    def execute_sql_file(self, file_path: str) -> bool:
        """
        Executa um arquivo SQL
        
        Args:
            file_path: Caminho para o arquivo SQL
            
        Returns:
            True se sucesso, False caso contrário
        """
        try:
            cursor = self.connection.cursor()
            
            with open(file_path, 'r', encoding='utf-8') as f:
                sql_content = f.read()
            
            # Dividir por ';' e executar cada comando separadamente
            commands = [cmd.strip() for cmd in sql_content.split(';') if cmd.strip()]
            
            for command in commands:
                if command:
                    cursor.execute(command)
            
            self.connection.commit()
            cursor.close()
            
            logger.info(f"Arquivo SQL executado com sucesso: {os.path.basename(file_path)}")
            return True
            
        except Exception as e:
            logger.error(f"Erro ao executar arquivo SQL {file_path}: {e}")
            self.connection.rollback()
            return False
    
    def table_exists(self, table_name: str) -> bool:
        """
        Verifica se a tabela já existe no banco
        
        Args:
            table_name: Nome da tabela
            
        Returns:
            True se existe, False caso contrário
        """
        try:
            cursor = self.connection.cursor()
            cursor.execute("""
                SELECT EXISTS (
                    SELECT FROM information_schema.tables 
                    WHERE table_name = %s
                );
            """, (table_name,))
            
            exists = cursor.fetchone()[0]
            cursor.close()
            return exists
            
        except Exception as e:
            logger.error(f"Erro ao verificar existência da tabela {table_name}: {e}")
            return False
    
    def get_table_row_count(self, table_name: str) -> int:
        """
        Retorna o número de linhas na tabela
        
        Args:
            table_name: Nome da tabela
            
        Returns:
            Número de linhas
        """
        try:
            cursor = self.connection.cursor()
            cursor.execute(f"SELECT COUNT(*) FROM {table_name};")
            count = cursor.fetchone()[0]
            cursor.close()
            return count
            
        except Exception as e:
            logger.error(f"Erro ao contar linhas da tabela {table_name}: {e}")
            return 0
    
    def clear_table_data(self, table_name: str) -> bool:
        """
        Limpa todos os dados da tabela
        
        Args:
            table_name: Nome da tabela
            
        Returns:
            True se sucesso, False caso contrário
        """
        try:
            cursor = self.connection.cursor()
            cursor.execute(f"TRUNCATE TABLE {table_name} RESTART IDENTITY CASCADE;")
            self.connection.commit()
            cursor.close()
            logger.info(f"Dados da tabela {table_name} foram limpos")
            return True
            
        except Exception as e:
            logger.error(f"Erro ao limpar tabela {table_name}: {e}")
            self.connection.rollback()
            return False
    
    def move_processed_files(self, table_info: Dict[str, str]) -> bool:
        """
        Move arquivos SQL processados para o diretório sql_processed
        
        Args:
            table_info: Informações da tabela
            
        Returns:
            True se sucesso, False caso contrário
        """
        try:
            table_name = table_info['table_name']
            table_path = table_info['table_path']
            
            # Criar diretório da tabela em sql_processed
            processed_table_dir = os.path.join(self.processed_dir, table_name)
            os.makedirs(processed_table_dir, exist_ok=True)
            
            # Mover arquivos CREATE
            for create_file in table_info['create_files']:
                filename = os.path.basename(create_file)
                # Adicionar timestamp ao nome do arquivo
                name, ext = os.path.splitext(filename)
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                new_filename = f"{name}_{timestamp}{ext}"
                new_path = os.path.join(processed_table_dir, new_filename)
                
                shutil.move(create_file, new_path)
                logger.info(f"Arquivo movido: {filename} -> {new_filename}")
            
            # Mover arquivos INSERT
            for insert_file in table_info['insert_files']:
                filename = os.path.basename(insert_file)
                # Adicionar timestamp ao nome do arquivo
                name, ext = os.path.splitext(filename)
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                new_filename = f"{name}_{timestamp}{ext}"
                new_path = os.path.join(processed_table_dir, new_filename)
                
                shutil.move(insert_file, new_path)
                logger.info(f"Arquivo movido: {filename} -> {new_filename}")
            
            # Remover diretório vazio da tabela
            if os.path.exists(table_path) and not os.listdir(table_path):
                os.rmdir(table_path)
                logger.info(f"Diretório vazio removido: {table_path}")
            
            return True
            
        except Exception as e:
            logger.error(f"Erro ao mover arquivos processados: {e}")
            return False

    def execute_table_sql(self, table_info: Dict[str, str], clear_existing: bool = False) -> bool:
        """
        Executa todos os arquivos SQL de uma tabela
        
        Args:
            table_info: Informações da tabela
            clear_existing: Se deve limpar dados existentes antes de inserir
            
        Returns:
            True se sucesso, False caso contrário
        """
        table_name = table_info['table_name']
        create_files = table_info['create_files']
        insert_files = table_info['insert_files']
        
        logger.info(f"Executando SQL para tabela: {table_name}")
        
        # Verificar se tabela já existe
        table_already_exists = self.table_exists(table_name)
        
        if table_already_exists:
            row_count = self.get_table_row_count(table_name)
            logger.info(f"Tabela {table_name} já existe com {row_count} registros")
            
            if clear_existing and row_count > 0:
                logger.info(f"Limpando dados existentes da tabela {table_name}...")
                if not self.clear_table_data(table_name):
                    logger.error(f"Erro ao limpar tabela {table_name}")
                    return False
            elif row_count > 0:
                logger.warning(f"Tabela {table_name} já possui dados. Pulando execução e movendo arquivos.")
                # Mover arquivos processados mesmo quando tabela já tem dados
                if not self.move_processed_files(table_info):
                    logger.warning(f"Erro ao mover arquivos processados para {table_name}")
                return True 
        
        success = True
        
        # Executar arquivos de criação apenas se tabela não existe
        if not table_already_exists:
            for create_file in create_files:
                logger.info(f"Executando CREATE TABLE: {os.path.basename(create_file)}")
                if not self.execute_sql_file(create_file):
                    logger.error(f"Erro ao executar CREATE TABLE para {table_name}")
                    success = False
                    break
        
        # Executar arquivos de inserção
        if success and insert_files:
            for insert_file in insert_files:
                logger.info(f"Executando INSERT: {os.path.basename(insert_file)}")
                if not self.execute_sql_file(insert_file):
                    logger.error(f"Erro ao executar INSERT para {table_name}")
                    success = False
                    break
        
        if success:
            final_count = self.get_table_row_count(table_name)
            logger.info(f"[OK] Tabela {table_name} executada com sucesso ({final_count} registros)")
            
            # Mover arquivos processados
            if not self.move_processed_files(table_info):
                logger.warning(f"Erro ao mover arquivos processados para {table_name}")
        else:
            logger.error(f"[ERRO] Erro ao executar tabela {table_name}")
        
        return success
    
    def execute_all_sql(self, clear_existing: bool = False) -> Dict[str, bool]:
        """
        Executa todos os arquivos SQL encontrados
        
        Args:
            clear_existing: Se deve limpar dados existentes antes de inserir
            
        Returns:
            Dicionário com resultados de cada tabela
        """
        results = {}
        
        # Conectar ao banco
        if not self.connect_database():
            return results
        
        try:
            # Obter arquivos SQL
            sql_files = self.get_sql_files()
            
            if not sql_files:
                logger.error("Nenhum arquivo SQL encontrado")
                return results
            
            logger.info(f"Executando {len(sql_files)} tabelas...")
            
            # Executar cada tabela
            for table_info in sql_files:
                table_name = table_info['table_name']
                results[table_name] = self.execute_table_sql(table_info, clear_existing)
            
            return results
            
        finally:
            self.disconnect_database()


def main():
    """Função principal"""
    print("=== Executor de Arquivos SQL ===")
    
    executor = SQLExecutor()
    results = executor.execute_all_sql()
    
    print("\n📊 Resultados:")
    for table_name, success in results.items():
        status = "✅" if success else "❌"
        print(f"  {status} {table_name}")


if __name__ == "__main__":
    main()
"""
Arquivo de configuração central para o projeto DataConverter
"""

import os
from dotenv import load_dotenv

# Carregar variáveis de ambiente do arquivo .env
load_dotenv()

# Configurações do banco PostgreSQL
DATABASE_CONFIG = {
    'host': os.getenv('DB_HOST', 'localhost'),
    'port': int(os.getenv('DB_PORT', 5432)),
    'database': os.getenv('DB_NAME', 'dataconverter_db'),
    'user': os.getenv('DB_USER', 'postgres'),
    'password': os.getenv('DB_PASSWORD', 'sua_senha_aqui')
}

# Configurações do processamento
PROCESSING_CONFIG = {
    'base_parquet_directory': 'data/parquet',
    'base_csv_directory': 'data/csv',
    'output_directory': os.getenv('OUTPUT_DIR', 'output/sql_generated'),
    'batch_size': int(os.getenv('BATCH_SIZE', 1000)),
    'max_workers': int(os.getenv('MAX_WORKERS', 4))
}

# Configurações de logging
LOGGING_CONFIG = {
    'level': 'INFO',
    'format': '%(asctime)s - %(levelname)s - %(message)s',
    'file': 'output/logs/conversion.log'
}
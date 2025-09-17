#!/usr/bin/env python3
"""
Script centralizador para executar todo o processo de conversão
"""

import os
import sys
from config.config import DATABASE_CONFIG, PROCESSING_CONFIG
from converters.csv_to_sql_converter import CSVToSQLConverter
from converters.parquet_to_sql_converter import ParquetToSQLConverter
from database.sql_executor import SQLExecutor

def check_requirements():
    """Verifica se os requisitos estão instalados"""
    try:
        import pandas
        import psycopg2
        import pyarrow
        return True
    except ImportError as e:
        print(f"❌ Dependência faltando: {e}")
        print("Execute: pip install -r requirements.txt")
        return False

def check_env_file():
    """Verifica se o arquivo .env existe"""
    if not os.path.exists(".env"):
        print("❌ Arquivo .env não encontrado!")
        print("Copie env_example.txt para .env e configure suas credenciais")
        return False
    return True

def main():
    """Função principal"""
    print(" Conversor DataConverter - CSV e Parquet para SQL")
    print("=" * 50)
    
    if not check_requirements():
        sys.exit(1)
    
    if not check_env_file():
        sys.exit(1)
    
    print("\n Opções:")
    print("1. 📄 Gerar arquivos SQL (CSV + Parquet)")
    print("2. 🗄️ Executar SQL e popular PostgreSQL")
    print("3. 🔄 Fazer ambos (Gerar + Executar)")
    print("4. ❌ Sair")
    
    while True:
        try:
            choice = input("\nEscolha (1-4): ").strip()
            
            if choice == "1":
                print("\n📄 Gerando arquivos SQL (CSV + Parquet)...")
                
                all_results = {}
                
                print("\n🔄 Processando arquivos CSV...")
                csv_converter = CSVToSQLConverter()
                csv_results = csv_converter.process_all_directories()
                all_results.update(csv_results)
                
                print("\n🔄 Processando arquivos Parquet...")
                parquet_converter = ParquetToSQLConverter()
                parquet_results = parquet_converter.process_all_directories()
                all_results.update(parquet_results)
                
                print("\n Resultados:")
                for table_name, success in all_results.items():
                    status = "✅" if success else "❌"
                    print(f"  {status} {table_name}")
                break
                
            elif choice == "2":
                print("\n🗄️ Executando arquivos SQL existentes...")
                
                print("\n🔄 Executando SQL (modo normal)...")
                executor = SQLExecutor()
                results = executor.execute_all_sql(clear_existing=False)
                
                print("\n📊 Resultados:")
                for table_name, success in results.items():
                    status = "✅" if success else "❌"
                    print(f"  {status} {table_name}")
                break
                
            elif choice == "3":
                print("\n🔄 Gerando SQL e executando (CSV + Parquet)...")
                
                all_results = {}
                
                print("\n🔄 Gerando arquivos SQL (CSV)...")
                csv_converter = CSVToSQLConverter()
                csv_results = csv_converter.process_all_directories()
                all_results.update(csv_results)
                
                print("\n🔄 Gerando arquivos SQL (Parquet)...")
                parquet_converter = ParquetToSQLConverter()
                parquet_results = parquet_converter.process_all_directories()
                all_results.update(parquet_results)
                
                print("\n🔄 Executando arquivos SQL gerados...")
                executor = SQLExecutor()
                execution_results = executor.execute_all_sql(clear_existing=False)
                
                # Combinar resultados
                all_results.update(execution_results)
                
                print("\n Resultados:")
                for table_name, success in all_results.items():
                    status = "✅" if success else "❌"
                    print(f"  {status} {table_name}")
                break
                
            elif choice == "4":
                print("👋 Saindo...")
                sys.exit(0)
                
            else:
                print("❌ Opção inválida!")
                
        except KeyboardInterrupt:
            print("\n👋 Cancelado pelo usuário")
            sys.exit(0)
        except Exception as e:
            print(f"❌ Erro: {e}")
            sys.exit(1)
    
    print("\n🎉 Processo concluído!")

if __name__ == "__main__":
    main()
#!/usr/bin/env python3
"""
Script de instalação do conversor Parquet para SQL
"""

import os
import sys
import subprocess
import psycopg2
from psycopg2.extensions import ISOLATION_LEVEL_AUTOCOMMIT

def install_requirements():
    """Instala as dependências Python"""
    print("📦 Instalando dependências...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Dependências instaladas!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Erro: {e}")
        return False

def create_env_file():
    """Cria o arquivo .env se não existir"""
    if not os.path.exists(".env"):
        print("📝 Criando arquivo .env...")
        try:
            with open(".env.example", "r", encoding="utf-8") as f:
                content = f.read()
            
            with open(".env", "w", encoding="utf-8") as f:
                f.write(content)
            
            print("✅ Arquivo .env criado!")
            print("⚠️  Configure suas credenciais no arquivo .env antes de continuar")
            return True
        except Exception as e:
            print(f"❌ Erro ao criar .env: {e}")
            return False
    else:
        print("✅ Arquivo .env já existe!")
        return True

def create_database():
    """Cria o banco de dados PostgreSQL"""
    print("🗄️ Criando banco de dados...")
    
    try:
        from dotenv import load_dotenv
        load_dotenv()
        
        db_config = {
            'host': os.getenv('DB_HOST', 'localhost'),
            'port': int(os.getenv('DB_PORT', 5432)),
            'database': 'postgres',
            'user': os.getenv('DB_USER', 'postgres'),
            'password': os.getenv('DB_PASSWORD', 'sua_senha_aqui')
        }
        
        # Conectar ao PostgreSQL 
        conn = psycopg2.connect(**db_config)
        conn.set_isolation_level(ISOLATION_LEVEL_AUTOCOMMIT)
        cursor = conn.cursor()
        
        # Obter nome do banco da variável de ambiente
        db_name = os.getenv('DB_NAME', 'pet_saude_db')
        
        # Verificar se o banco já existe
        cursor.execute("SELECT 1 FROM pg_database WHERE datname = %s", (db_name,))
        exists = cursor.fetchone()
        
        if exists:
            print(f"✅ Banco de dados '{db_name}' já existe!")
        else:
            cursor.execute(f"""
                CREATE DATABASE {db_name}
                WITH 
                OWNER = postgres
                ENCODING = 'UTF8'
                LC_COLLATE = 'Portuguese_Brazil.1252'
                LC_CTYPE = 'Portuguese_Brazil.1252'
                TABLESPACE = pg_default
                CONNECTION LIMIT = -1;
            """)
            print(f"✅ Banco de dados '{db_name}' criado com sucesso!")
        
        # Fechar conexão
        cursor.close()
        conn.close()
        
        return True
        
    except Exception as e:
        print(f"❌ Erro ao criar banco de dados: {e}")
        print("💡 Verifique se:")
        print("   - PostgreSQL está rodando")
        print("   - As credenciais no .env estão corretas")
        print("   - O usuário tem permissões para criar bancos")
        return False

def main():
    """Função principal"""
    print("🚀 Instalador - Conversor DataConverter")
    print("=" * 40)
    
    # Instalar dependências
    if not install_requirements():
        return False
    
    if not create_env_file():
        return False
    
    print("\n⚠️  IMPORTANTE: Configure suas credenciais no arquivo .env antes de continuar!")
    input("Pressione Enter quando tiver configurado o .env...")
    
    if not create_database():
        return False
    
    print("\n🎉 Instalação concluída!")
    print("\n📋 Próximos passos:")
    print("1. Execute: python run.py")
    print("2. Escolha a opção desejada para converter seus dados")
    
    return True

if __name__ == "__main__":
    main()

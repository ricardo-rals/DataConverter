-- Script para configuração do banco de dados PostgreSQL
-- Execute este script como superusuário (postgres) antes de executar o conversor
-- NOTA: O nome do banco será obtido da variável de ambiente DB_NAME

-- Criar banco de dados (substitua ${DB_NAME} pela variável de ambiente)
-- CREATE DATABASE ${DB_NAME}
--     WITH 
--     OWNER = postgres
--     ENCODING = 'UTF8'
--     LC_COLLATE = 'Portuguese_Brazil.1252'
--     LC_CTYPE = 'Portuguese_Brazil.1252'
--     TABLESPACE = pg_default
--     CONNECTION LIMIT = -1;

-- Conectar ao banco criado
-- \c ${DB_NAME};

-- Configurar permissões
GRANT ALL PRIVILEGES ON SCHEMA pa_mvm TO postgres;
GRANT ALL PRIVILEGES ON ALL TABLES IN SCHEMA pa_mvm TO postgres;
GRANT ALL PRIVILEGES ON ALL SEQUENCES IN SCHEMA pa_mvm TO postgres;

-- Configurações de performance para grandes volumes de dados
ALTER SYSTEM SET shared_buffers = '256MB';
ALTER SYSTEM SET effective_cache_size = '1GB';
ALTER SYSTEM SET maintenance_work_mem = '64MB';
ALTER SYSTEM SET checkpoint_completion_target = 0.9;
ALTER SYSTEM SET wal_buffers = '16MB';
ALTER SYSTEM SET default_statistics_target = 100;

-- Recarregar configurações
SELECT pg_reload_conf();

-- Verificar configurações
SELECT name, setting, unit, context 
FROM pg_settings 
WHERE name IN ('shared_buffers', 'effective_cache_size', 'maintenance_work_mem');

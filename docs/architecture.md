# 🏗️ Arquitetura do Sistema DataConverter

Este documento descreve a arquitetura e organização do sistema DataConverter.

## 📋 Visão Geral

O DataConverter é um sistema modular de conversão de dados que transforma arquivos CSV e Parquet em scripts SQL executáveis no PostgreSQL. O sistema foi projetado com foco em:

- **Modularidade**: Separação clara de responsabilidades
- **Flexibilidade**: Configuração via variáveis de ambiente
- **Manutenibilidade**: Código organizado e documentado
- **Escalabilidade**: Estrutura preparada para crescimento

## 🏛️ Arquitetura em Camadas

```
┌──────────────────────────────────────────────────────────────┐
│                    🖥️ Interface (CLI)                        │
├──────────────────────────────────────────────────────────────┤
│                    🔄 Conversores                           │
│  ┌─────────────────┐  ┌─────────────────────────────────┐    │
│  │   CSV Converter │  │      Parquet Converter          │    │
│  └─────────────────┘  └─────────────────────────────────┘    │
├─────────────────────────────────────────────────────────────┤
│                    🗄️ Camada de Dados                      │
│  ┌─────────────────┐  ┌─────────────────────────────────┐  │
│  │   SQL Executor  │  │        Database Config          │  │
│  └─────────────────┘  └─────────────────────────────────┘  │
├─────────────────────────────────────────────────────────────┤
│                    ⚙️ Configuração                        │
│  ┌─────────────────┐  ┌─────────────────────────────────┐  │
│  │   Environment   │  │         Logging System          │  │
│  └─────────────────┘  └─────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

## 📁 Estrutura de Módulos

### 🧠 `src/` - Código Fonte Principal

#### 🔄 `converters/` - Módulos de Conversão
- **Responsabilidade**: Converter arquivos de dados para SQL
- **Classes Principais**:
  - `CSVToSQLConverter`: Converte arquivos CSV
  - `ParquetToSQLConverter`: Converte arquivos Parquet
- **Funcionalidades**:
  - Análise automática de schema
  - Geração de scripts CREATE TABLE
  - Geração de scripts INSERT
  - Processamento em lotes

#### 🗄️ `database/` - Módulos de Banco de Dados
- **Responsabilidade**: Executar SQL no PostgreSQL
- **Classes Principais**:
  - `SQLExecutor`: Executa scripts SQL
- **Funcionalidades**:
  - Conexão com PostgreSQL
  - Execução de scripts
  - Gerenciamento de transações
  - Movimentação de arquivos processados

#### ⚙️ `config/` - Configurações
- **Responsabilidade**: Gerenciar configurações do sistema
- **Classes Principais**:
  - `config.py`: Configurações centralizadas
- **Funcionalidades**:
  - Carregamento de variáveis de ambiente
  - Configurações de banco de dados
  - Configurações de processamento
  - Configurações de logging

#### 💻 `cli/` - Interface de Linha de Comando
- **Responsabilidade**: Interface do usuário
- **Classes Principais**:
  - `run_conversion.py`: Menu interativo principal
- **Funcionalidades**:
  - Menu de opções
  - Validação de entrada
  - Orquestração de processos

#### 🛠️ `utils/` - Utilitários
- **Responsabilidade**: Funções auxiliares (preparado para expansão)
- **Funcionalidades Futuras**:
  - Validação de dados
  - Gerenciamento de arquivos
  - Utilitários de logging

### 📊 `data/` - Dados de Entrada

#### 📄 `csv/` - Arquivos CSV
- Estrutura: `data/csv/{nome_tabela}/{arquivos.csv}`
- Convenção: Nome da pasta = nome da tabela no banco

#### 📦 `parquet/` - Arquivos Parquet
- Estrutura: `data/parquet/{nome_tabela}/{arquivos.parquet}`
- Suporte a arquivos aninhados em subdiretórios

### 📤 `output/` - Saídas do Sistema

#### 📄 `sql_generated/` - Scripts SQL Gerados
- Scripts CREATE TABLE
- Scripts INSERT com dados
- Organizados por tabela

#### ✅ `sql_processed/` - Scripts SQL Executados
- Scripts já executados no banco
- Movidos automaticamente após execução

#### 📋 `logs/` - Logs do Sistema
- Logs de conversão
- Logs de execução
- Logs de erro

## 🔄 Fluxo de Dados

### 1. Entrada de Dados
```
Arquivos CSV/Parquet → data/{tipo}/{tabela}/
```

### 2. Análise e Conversão
```
Arquivos → Análise de Schema → Geração SQL → output/sql_generated/
```

### 3. Execução no Banco
```
Scripts SQL → PostgreSQL → output/sql_processed/
```

## ⚙️ Configuração

### Variáveis de Ambiente
- **Banco de Dados**: `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_USER`, `DB_PASSWORD`
- **Processamento**: `BATCH_SIZE`, `MAX_WORKERS`, `OUTPUT_DIR`
- **Logging**: Configurado automaticamente

### Arquivo `.env`
```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=pet_saude_db
DB_USER=postgres
DB_PASSWORD=sua_senha
OUTPUT_DIR=output/sql_generated
BATCH_SIZE=1000
MAX_WORKERS=4
```

## 🧪 Testes

### Estrutura de Testes
```
tests/
├── unit/           # Testes unitários por módulo
├── integration/    # Testes de integração
└── fixtures/       # Dados de teste
```

### Cobertura de Testes
- **Unitários**: Testam funções individuais
- **Integração**: Testam fluxos completos
- **Fixtures**: Dados de teste reutilizáveis

## 🚀 Scripts de Execução

### `run.py` - Script Principal
- Ponto de entrada recomendado
- Configuração automática de paths
- Interface amigável

### `main.py` - Ponto de Entrada Alternativo
- Alternativa ao run.py
- Mesma funcionalidade

### `scripts/install.py` - Instalador
- Instalação automática de dependências
- Criação do banco de dados
- Configuração inicial

## 🔒 Segurança

### Credenciais
- Armazenadas em variáveis de ambiente
- Arquivo `.env` não versionado
- Template seguro em `.env.example`

### Validação
- Validação de entrada de dados
- Tratamento de erros robusto
- Logs de auditoria

## 📈 Performance

### Otimizações Implementadas
- Processamento em lotes
- Workers paralelos
- Conexões otimizadas com PostgreSQL

### Configurações Recomendadas
- **Batch Size**: 1000-5000 registros
- **Max Workers**: 2-4 processos
- **PostgreSQL**: 2GB+ RAM

## 🔮 Extensibilidade

### Pontos de Extensão
- **Novos Conversores**: Adicionar em `src/converters/`
- **Novos Utilitários**: Adicionar em `src/utils/`
- **Novos Testes**: Adicionar em `tests/`

### Padrões de Desenvolvimento
- Classes base para reutilização
- Interfaces bem definidas
- Documentação completa

## 📚 Documentação

### Arquivos de Documentação
- `README.md`: Guia principal
- `docs/architecture.md`: Este arquivo
- `docs/environment_variables.md`: Guia de configuração

### Comentários no Código
- Docstrings em todas as funções
- Comentários explicativos
- Exemplos de uso

---

Esta arquitetura garante que o sistema seja **modular**, **flexível** e **fácil de manter**, permitindo futuras expansões e melhorias sem comprometer a estabilidade existente.

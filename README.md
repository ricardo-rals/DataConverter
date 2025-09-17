# 🏥 DataConverter - Conversor de Dados para PostgreSQL

Sistema completo e organizado para converter arquivos **CSV** e **Parquet** para SQL e popular banco de dados PostgreSQL automaticamente.

## ✨ Funcionalidades

- ✅ **Conversão CSV → SQL** com análise automática de schema
- ✅ **Conversão Parquet → SQL** com suporte a arquivos aninhados
- ✅ **Execução automática** de scripts SQL no PostgreSQL
- ✅ **Configuração flexível** via variáveis de ambiente
- ✅ **Estrutura organizada** com separação clara de responsabilidades
- ✅ **Interface amigável** com menu interativo
- ✅ **Logging completo** com arquivos de log organizados
- ✅ **Documentação detalhada** de todas as funcionalidades

## 🏗️ Estrutura do Projeto

```
DataConverter/
├── 📁 src/                          # 🧠 Código fonte principal
│   ├── 📁 converters/               # 🔄 Módulos de conversão
│   │   ├── __init__.py
│   │   ├── csv_to_sql_converter.py  # Conversor CSV → SQL
│   │   └── parquet_to_sql_converter.py  # Conversor Parquet → SQL
│   ├── 📁 database/                 # 🗄️ Módulos de banco de dados
│   │   ├── __init__.py
│   │   └── sql_executor.py          # Executor de SQL no PostgreSQL
│   ├── 📁 config/                   # ⚙️ Configurações centralizadas
│   │   ├── __init__.py
│   │   └── config.py                # Configurações do sistema
│   ├── 📁 cli/                      # 💻 Interface de linha de comando
│   │   ├── __init__.py
│   │   └── run_conversion.py        # Menu interativo principal
│   └── 📁 utils/                    # 🛠️ Utilitários (preparado para expansão)
│       └── __init__.py
├── 📁 data/                         # 📊 Dados de entrada
│   ├── 📁 csv/                      # 📄 Arquivos CSV para conversão
│   │   ├── diabetes/                # Exemplo: pasta = nome da tabela
│   │   └── insurance/
│   └── 📁 parquet/                  # 📦 Arquivos Parquet para conversão
│       ├── PA_MVM200801/            # Exemplo: pasta = nome da tabela
│       └── SIH/
├── 📁 output/                       # 📤 Saídas do sistema
│   ├── 📁 sql_generated/            # 📄 Scripts SQL gerados
│   ├── 📁 sql_processed/            # ✅ Scripts SQL já executados
│   └── 📁 logs/                     # 📋 Logs do sistema
├── 📁 scripts/                      # 🔧 Scripts auxiliares
│   ├── install.py                   # 🚀 Instalador automático
│   └── database_setup.sql           # 🗄️ Script de configuração do banco
├── 📁 tests/                        # 🧪 Testes automatizados (estrutura preparada)
│   ├── unit/                        # Testes unitários
│   ├── integration/                 # Testes de integração
│   └── fixtures/                    # Dados de teste
├── 📁 docs/                         # 📚 Documentação
│   └── environment_variables.md     # 📖 Guia de variáveis de ambiente
├── 🚀 run.py                        # ▶️ Script principal de execução
├── 📄 main.py                       # 🔄 Ponto de entrada alternativo
├── ⚙️ .env.example                  # 📝 Template de configuração
├── 🚫 .gitignore                    # 🚫 Arquivos ignorados pelo Git
├── 📋 requirements.txt              # 📦 Dependências Python
├── 📖 README.md                     # 📚 Este arquivo
```

## 🚀 Instalação e Configuração

### 1. Instalação Automática

```bash
# Clonar ou baixar o projeto
git clone <url-do-repositorio>
cd PET-Saude

# Executar instalador automático
python scripts/install.py
```

O instalador irá:
- 📦 Instalar todas as dependências Python automaticamente
- 📝 Criar arquivo `.env` baseado no template
- 🗄️ Criar banco de dados PostgreSQL (nome configurável)
- ⚠️ Pausar para você configurar suas credenciais

### 2. Configuração Manual

Se preferir configurar manualmente:

```bash
# Instalar dependências
pip install -r requirements.txt

# Copiar template de configuração
cp .env.example .env

# Editar configurações
notepad .env  # Windows
nano .env     # Linux/Mac
```

### 3. Configurar Variáveis de Ambiente

Edite o arquivo `.env` com suas configurações:

```env
# Configurações do Banco de Dados PostgreSQL
DB_HOST=localhost
DB_PORT=5432
DB_NAME=seu_db_aqui
DB_USER=postgres
DB_PASSWORD=sua_senha_aqui

# Configurações de Processamento (opcionais)
OUTPUT_DIR=output/sql_generated
BATCH_SIZE=1000
MAX_WORKERS=4
```

> 📚 **Documentação Completa**: Veja [docs/environment_variables.md](docs/environment_variables.md) para todas as variáveis disponíveis e exemplos de uso.

## 🎯 Como Usar

### Executar o Sistema

```bash
# Método recomendado
python run.py

# Método alternativo
python main.py
```

### Menu de Opções

O sistema oferece um menu interativo com as seguintes opções:

#### 1. 📄 Gerar arquivos SQL (CSV + Parquet)
- Analisa arquivos CSV e Parquet automaticamente
- Gera scripts CREATE TABLE baseados no schema detectado
- Gera scripts INSERT com os dados dos arquivos
- **NÃO executa** no banco de dados

#### 2. 🗄️ Executar SQL e popular PostgreSQL
- Executa arquivos SQL já gerados
- Popula banco de dados automaticamente
- Move arquivos processados para `output/sql_processed/`

#### 3. 🔄 Fazer ambos (Gerar + Executar)
- Gera arquivos SQL
- Executa automaticamente no banco
- Processo completo em uma operação

#### 4. ❌ Sair
- Encerra o programa

## 📊 Como Organizar Seus Dados

### Para Arquivos CSV

```
data/csv/
├── diabetes/              # Nome da pasta = nome da tabela
│   └── diabetes.csv
├── insurance/
│   └── insurance.csv
└── pacientes/
    ├── dados_2023.csv
    └── dados_2024.csv
```

### Para Arquivos Parquet

```
data/parquet/
├── pa_mvm200801/         # Nome da pasta = nome da tabela
│   ├── part-00001.parquet
│   ├── part-00002.parquet
│   └── part-00003.parquet
└── sih/
    ├── RDAC0801.parquet/
    │   └── arquivo.parquet
    └── RDAL0801.parquet/
        └── arquivo.parquet
```

## ⚙️ Configurações Avançadas

### Variáveis de Ambiente Disponíveis

| Variável | Descrição | Padrão | Obrigatória |
|----------|-----------|--------|-------------|
| `DB_HOST` | Host do PostgreSQL | `localhost` | ❌ |
| `DB_PORT` | Porta do PostgreSQL | `5432` | ❌ |
| `DB_NAME` | Nome do banco | - | ✅ |
| `DB_USER` | Usuário do banco | `postgres` | ❌ |
| `DB_PASSWORD` | Senha do banco | - | ✅ |
| `OUTPUT_DIR` | Diretório de saída | `output/sql_generated` | ❌ |
| `BATCH_SIZE` | Tamanho do lote | `1000` | ❌ |
| `MAX_WORKERS` | Workers paralelos | `4` | ❌ |

### Personalizar Conversores

```python
# Para CSV
converter = CSVToSQLConverter("caminho/personalizado")

# Para Parquet
converter = ParquetToSQLConverter("caminho/personalizado")

# Para SQL
executor = SQLExecutor("diretorio/sql")
```

## 🔧 Comandos Úteis

### Verificar Status do Banco
```bash
# Usando o nome do banco configurado no .env
psql -U postgres -d $DB_NAME -c "\dt"
```

### Limpar Dados de uma Tabela
```sql
TRUNCATE TABLE nome_da_tabela RESTART IDENTITY CASCADE;
```

### Ver Tabelas Criadas
```sql
SELECT table_name FROM information_schema.tables 
WHERE table_schema = 'public';
```

### Verificar Logs
```bash
# Windows
type output/logs/conversion.log

# Linux/Mac
cat output/logs/conversion.log
```

## 🐛 Solução de Problemas

### Erro de Conexão com PostgreSQL
```
❌ Erro ao conectar com PostgreSQL
```
**Solução:**
1. Verifique se PostgreSQL está rodando
2. Confirme credenciais no arquivo `.env`
3. Teste conexão: `psql -U postgres -h localhost`

### Erro de Permissões
```
❌ Erro ao criar banco de dados
```
**Solução:**
1. Execute como administrador
2. Verifique se usuário tem permissões
3. Use: `GRANT ALL PRIVILEGES ON DATABASE postgres TO seu_usuario;`

### Arquivos Não Encontrados
```
❌ Nenhum diretório CSV/Parquet encontrado
```
**Solução:**
1. Crie as pastas `data/csv/` e `data/parquet/`
2. Adicione seus arquivos nas pastas
3. Verifique estrutura de diretórios

### Erro de Memória
```
❌ Erro ao processar arquivo grande
```
**Solução:**
1. Reduza `BATCH_SIZE` no `.env`
2. Aumente memória do PostgreSQL
3. Processe arquivos menores

## 📈 Performance

### Configurações Recomendadas
- **Batch Size:** 1000-5000 registros
- **Max Workers:** 2-4 processos
- **PostgreSQL:** 2GB+ RAM
- **Disco:** SSD recomendado

### Otimizações
- Use índices nas colunas de busca
- Configure `shared_buffers` no PostgreSQL
- Processe arquivos em lotes menores

## 🧪 Desenvolvimento

### Estrutura de Testes
```
tests/
├── unit/                    # Testes unitários
├── integration/             # Testes de integração
└── fixtures/                # Dados de teste
```

### Executar Testes
```bash
# Instalar dependências de teste
pip install pytest pytest-cov

# Executar todos os testes
pytest

# Executar com cobertura
pytest --cov=src
```

## 📚 Documentação

- **[🚀 Guia de Início Rápido](docs/quick_start.md)**: Comece em 5 minutos
- **[Variáveis de Ambiente](docs/environment_variables.md)**: Guia completo de configuração
- **[Arquitetura do Sistema](docs/architecture.md)**: Estrutura e organização do código
- **[Estrutura do Projeto](#-estrutura-do-projeto)**: Organização dos arquivos

## 🤝 Contribuição

1. Fork o projeto
2. Crie uma branch para sua feature (`git checkout -b feature/AmazingFeature`)
3. Commit suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. Push para a branch (`git push origin feature/AmazingFeature`)
5. Abra um Pull Request

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo `LICENSE` para mais detalhes.

## 🎉 Agradecimentos

- Equipe PET-Saude
- Comunidade Python
- PostgreSQL Community

---

**🚀 Pronto para usar!** Execute `python run.py` e comece a converter seus dados!
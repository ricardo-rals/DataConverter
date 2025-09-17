# 🚀 Guia de Início Rápido - DataConverter

Este guia te levará do zero ao funcionamento do sistema em poucos minutos.

## ⚡ Instalação em 3 Passos

### 1. Instalar Dependências
```bash
python scripts/install.py
```

### 2. Configurar Banco
Edite o arquivo `.env`:
```env
DB_PASSWORD=sua_senha_do_postgresql
```

### 3. Executar Sistema
```bash
python run.py
```

## 📊 Teste Rápido

### 1. Adicionar Dados de Teste
```bash
# Criar diretório de teste
mkdir -p data/csv/teste

# Criar arquivo CSV de exemplo
echo "nome,idade,cidade" > data/csv/teste/teste.csv
echo "João,25,São Paulo" >> data/csv/teste/teste.csv
echo "Maria,30,Rio de Janeiro" >> data/csv/teste/teste.csv
```

### 2. Executar Conversão
```bash
python run.py
# Escolha opção 1: Gerar arquivos SQL
```

### 3. Verificar Resultado
```bash
# Ver arquivos gerados
ls output/sql_generated/teste/

# Ver logs
cat output/logs/conversion.log
```

## 🎯 Comandos Essenciais

| Comando | Descrição |
|---------|-----------|
| `python run.py` | Executar sistema |
| `python scripts/install.py` | Instalar dependências |
| `ls data/csv/` | Ver arquivos CSV |
| `ls output/sql_generated/` | Ver SQL gerados |
| `cat output/logs/conversion.log` | Ver logs |

## 🔧 Configuração Mínima

### Arquivo `.env` Essencial
```env
DB_PASSWORD=sua_senha
```

### Estrutura Mínima de Dados
```
data/
├── csv/
│   └── minha_tabela/
│       └── dados.csv
└── parquet/
    └── outra_tabela/
        └── dados.parquet
```

## ❓ Problemas Comuns

### Erro: "Módulo não encontrado"
```bash
pip install -r requirements.txt
```

### Erro: "Banco não existe"
```bash
python scripts/install.py
```

### Erro: "Arquivo não encontrado"
```bash
mkdir -p data/csv/sua_tabela
# Adicione seus arquivos CSV/Parquet aqui
```

## 🎉 Próximos Passos

1. **Adicione seus dados** em `data/csv/` ou `data/parquet/`
2. **Execute o sistema** com `python run.py`
3. **Escolha a opção 3** para gerar e executar tudo
4. **Verifique os resultados** no PostgreSQL

---

**🎯 Em 5 minutos você terá o sistema funcionando!**

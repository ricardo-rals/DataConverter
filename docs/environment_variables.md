# 🔧 Variáveis de Ambiente - DataConverter

Este documento descreve todas as variáveis de ambiente disponíveis no sistema DataConverter.

## 📋 Variáveis Disponíveis

### Configurações do Banco de Dados

| Variável | Descrição | Padrão | Obrigatória |
|----------|-----------|--------|-------------|
| `DB_HOST` | Host do servidor PostgreSQL | `localhost` | ❌ |
| `DB_PORT` | Porta do servidor PostgreSQL | `5432` | ❌ |
| `DB_NAME` | Nome do banco de dados | `pet_saude_db` | ❌ |
| `DB_USER` | Usuário do PostgreSQL | `postgres` | ❌ |
| `DB_PASSWORD` | Senha do PostgreSQL | - | ✅ |

### Configurações de Processamento

| Variável | Descrição | Padrão | Obrigatória |
|----------|-----------|--------|-------------|
| `OUTPUT_DIR` | Diretório de saída dos arquivos SQL | `output/sql_generated` | ❌ |
| `BATCH_SIZE` | Tamanho do lote para processamento | `1000` | ❌ |
| `MAX_WORKERS` | Número máximo de workers paralelos | `4` | ❌ |

## 🚀 Como Usar

### 1. Arquivo .env (Recomendado)

Crie um arquivo `.env` na raiz do projeto:

```env
# Configurações do banco de dados PostgreSQL
DB_HOST=localhost
DB_PORT=5432
DB_NAME=meu_banco_personalizado
DB_USER=postgres
DB_PASSWORD=minha_senha_segura

# Configurações de processamento (opcionais)
BATCH_SIZE=2000
MAX_WORKERS=8
OUTPUT_DIR=output/sql_generated
```

### 2. Variáveis de Sistema

Defina as variáveis no seu sistema operacional:

**Windows (PowerShell):**
```powershell
$env:DB_NAME="meu_banco_personalizado"
$env:DB_PASSWORD="minha_senha_segura"
```

**Linux/Mac (Bash):**
```bash
export DB_NAME="meu_banco_personalizado"
export DB_PASSWORD="minha_senha_segura"
```

## 🔒 Segurança

- **NUNCA** commite o arquivo `.env` no Git
- Use senhas fortes para `DB_PASSWORD`
- Considere usar diferentes bancos para desenvolvimento/produção
- O arquivo `.env.example` serve como template seguro

## 🎯 Exemplos de Uso

### Desenvolvimento Local
```env
DB_NAME=pet_saude_dev
DB_PASSWORD=dev123
BATCH_SIZE=500
```

### Produção
```env
DB_NAME=pet_saude_prod
DB_PASSWORD=senha_super_segura_123
BATCH_SIZE=5000
MAX_WORKERS=16
```

### Testes
```env
DB_NAME=pet_saude_test
DB_PASSWORD=test123
BATCH_SIZE=100
```

## ⚠️ Notas Importantes

1. **Valores Padrão**: Se uma variável não for definida, o sistema usará o valor padrão
2. **Tipos de Dados**: 
   - `DB_PORT`, `BATCH_SIZE`, `MAX_WORKERS` devem ser números inteiros
   - Outras variáveis são strings
3. **Caminhos**: Use barras normais `/` para caminhos, mesmo no Windows
4. **Reinicialização**: Após alterar variáveis, reinicie o sistema

## 🐛 Solução de Problemas

### Erro: "Banco de dados não encontrado"
- Verifique se `DB_NAME` está correto
- Confirme se o banco existe no PostgreSQL
- Execute `python scripts/install.py` para criar o banco

### Erro: "Conexão recusada"
- Verifique `DB_HOST` e `DB_PORT`
- Confirme se PostgreSQL está rodando
- Verifique credenciais (`DB_USER` e `DB_PASSWORD`)

### Erro: "Diretório não encontrado"
- Verifique se `OUTPUT_DIR` existe
- Crie o diretório manualmente se necessário
- Verifique permissões de escrita

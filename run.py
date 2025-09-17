#!/usr/bin/env python3
"""
DataConverter - Sistema de Conversão de Dados para PostgreSQL
Script de execução direta
"""

import os
import sys

# Adicionar o diretório src ao path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

# Importar diretamente do módulo
from cli.run_conversion import main

if __name__ == "__main__":
    main()

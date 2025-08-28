#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script principal do projeto COVID-19
Executa todo o pipeline: extração, limpeza, inserção no MySQL e geração de relatório
"""

import os
import sys
import time
from datetime import datetime

# Adiciona o diretório raiz ao path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def executar_pipeline():
    """
    Executa todo o pipeline do projeto COVID-19
    """
    print("=" * 60)
    print("🚀 PROJETO COVID-19 - ANÁLISE DE DADOS")
    print("=" * 60)
    print(f"⏰ Iniciado em: {datetime.now().strftime('%d/%m/%Y às %H:%M:%S')}")
    print()
    
    # Lista de etapas do pipeline
    etapas = [
        ("01 - Extração e Limpeza", "scripts.extrair_limpar"),
        ("02 - Inserção no MySQL", "scripts.inserir_mysql"),
        ("03 - Geração de Relatório", "scripts.gerar_relatorio")
    ]
    
    resultados = []
    
    for nome_etapa, modulo in etapas:
        print(f"🔄 Executando {nome_etapa}...")
        print("-" * 40)
        
        try:
            # Importa e executa o módulo
            if modulo == "scripts.extrair_limpar":
                from scripts.extrair_limpar import extrair_limpar_dados
                sucesso = extrair_limpar_dados() is not None
            elif modulo == "scripts.inserir_mysql":
                from scripts.inserir_mysql import inserir_dados_mysql
                sucesso = inserir_dados_mysql()
            elif modulo == "scripts.gerar_relatorio":
                from scripts.gerar_relatorio import gerar_relatorio_completo
                sucesso = gerar_relatorio_completo()
            
            if sucesso:
                print(f"✅ {nome_etapa} concluída com sucesso!")
                resultados.append((nome_etapa, "✅ SUCESSO"))
            else:
                print(f"❌ {nome_etapa} falhou!")
                resultados.append((nome_etapa, "❌ FALHA"))
                
        except Exception as e:
            print(f"💥 Erro durante {nome_etapa}: {str(e)}")
            resultados.append((nome_etapa, f"💥 ERRO: {str(e)}"))
        
        print()
        time.sleep(1)  # Pequena pausa entre etapas
    
    # Resumo final
    print("=" * 60)
    print("📊 RESUMO DO PIPELINE")
    print("=" * 60)
    
    for etapa, status in resultados:
        print(f"{etapa}: {status}")
    
    # Verifica se todas as etapas foram bem-sucedidas
    sucessos = sum(1 for _, status in resultados if "✅" in status)
    total_etapas = len(etapas)
    
    print()
    if sucessos == total_etapas:
        print("🎉 PARABÉNS! Todas as etapas foram executadas com sucesso!")
        print("📁 Verifique os arquivos gerados na pasta 'outputs'")
    else:
        print(f"⚠️  {total_etapas - sucessos} etapa(s) falharam. Verifique os erros acima.")
    
    print(f"\n⏰ Finalizado em: {datetime.now().strftime('%d/%m/%Y às %H:%M:%S')}")
    print("=" * 60)

def mostrar_ajuda():
    """
    Mostra informações de ajuda sobre o projeto
    """
    print("=" * 60)
    print("📚 AJUDA - PROJETO COVID-19")
    print("=" * 60)
    print()
    print("Este projeto analisa dados de COVID-19 no Brasil:")
    print()
    print("📋 REQUISITOS:")
    print("   - Python 3.7+")
    print("   - MySQL Server")
    print("   - Arquivo caso_full.csv.gz do brasil.io")
    print()
    print("🔧 DEPENDÊNCIAS:")
    print("   - pandas")
    print("   - mysql-connector-python")
    print("   - reportlab")
    print()
    print("📁 ESTRUTURA:")
    print("   - data/           : Dados brutos e limpos")
    print("   - outputs/        : Relatórios gerados")
    print("   - scripts/        : Scripts de processamento")
    print()
    print("🚀 USO:")
    print("   python main.py                    # Executa todo o pipeline")
    print("   python scripts/extrair_limpar.py  # Apenas extração/limpeza")
    print("   python scripts/inserir_mysql.py   # Apenas inserção no MySQL")
    print("   python scripts/gerar_relatorio.py # Apenas geração de relatório")
    print()
    print("⚙️  CONFIGURAÇÃO:")
    print("   - Edite config.py com suas configurações do MySQL")
    print("   - Coloque o arquivo caso_full.csv.gz na pasta data/")
    print()

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] in ["-h", "--help", "help"]:
        mostrar_ajuda()
    else:
        executar_pipeline()

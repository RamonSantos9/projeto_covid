import pandas as pd
import numpy as np
import os
import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import DATA_DIR, OUTPUTS_DIR

def extrair_limpar_dados():
    """
    Extrai e limpa os dados de COVID-19 do arquivo caso_full.csv.gz
    """
    print("🚀 Iniciando extração e limpeza dos dados...")
    
    # Caminho para o arquivo
    caminho_arquivo = os.path.join(DATA_DIR, "caso_full.csv.gz")
    
    if not os.path.exists(caminho_arquivo):
        print(f"❌ Arquivo não encontrado: {caminho_arquivo}")
        print("📥 Por favor, baixe o arquivo caso_full.csv.gz do site brasil.io")
        return None
    
    try:
        # Carrega os dados
        print("📊 Carregando dados...")
        df = pd.read_csv(caminho_arquivo, compression='gzip')
        
        print(f"✅ Dados carregados com sucesso! Total de registros: {len(df):,}")
        print(f"📋 Colunas disponíveis: {list(df.columns)}")
        
        # Mostra as primeiras linhas
        print("\n📊 Pré-visualização dos dados:")
        print(df.head())
        
        # Mapeia as colunas corretas
        # O arquivo tem colunas diferentes das esperadas
        colunas_mapeadas = {
            'city': 'city',
            'state': 'state',
            'confirmed': 'last_available_confirmed',  # Coluna correta
            'deaths': 'last_available_deaths',       # Coluna correta
            'estimated_population': 'estimated_population',
            'date': 'date'
        }
        
        # Mantém apenas colunas que interessam
        colunas = ['city', 'state', 'last_available_confirmed', 'last_available_deaths', 'estimated_population', 'date']
        df = df[colunas].copy()
        
        # Renomeia as colunas para o formato esperado
        df = df.rename(columns={
            'last_available_confirmed': 'confirmed',
            'last_available_deaths': 'deaths'
        })
        
        # Remove linhas sem cidade (linhas de total do estado)
        df_antes = len(df)
        df = df.dropna(subset=['city'])
        df_depois = len(df)
        
        print(f"\n🧹 Limpeza: {df_antes - df_depois} registros removidos (sem cidade)")
        
        # Converte tipos de dados
        df['date'] = pd.to_datetime(df['date'])
        df['confirmed'] = pd.to_numeric(df['confirmed'], errors='coerce').fillna(0)
        df['deaths'] = pd.to_numeric(df['deaths'], errors='coerce').fillna(0)
        df['estimated_population'] = pd.to_numeric(df['estimated_population'], errors='coerce').fillna(0)
        
        # Remove registros com valores negativos
        df = df[(df['confirmed'] >= 0) & (df['deaths'] >= 0) & (df['estimated_population'] >= 0)]
        
        # Estatísticas dos dados limpos
        print(f"\n📈 Estatísticas dos dados limpos:")
        print(f"   - Total de cidades: {df['city'].nunique()}")
        print(f"   - Total de estados: {df['state'].nunique()}")
        print(f"   - Período: {df['date'].min().strftime('%d/%m/%Y')} a {df['date'].max().strftime('%d/%m/%Y')}")
        print(f"   - Total de casos confirmados: {df['confirmed'].sum():,}")
        print(f"   - Total de mortes: {df['deaths'].sum():,}")
        
        # Salva dados limpos
        caminho_saida = os.path.join(DATA_DIR, "casos_limpos.csv")
        df.to_csv(caminho_saida, index=False)
        print(f"\n💾 Arquivo limpo salvo com sucesso em: {caminho_saida}")
        
        return df
        
    except Exception as e:
        print(f"❌ Erro durante a extração: {str(e)}")
        return None

if __name__ == "__main__":
    df = extrair_limpar_dados()
    if df is not None:
        print("\n🎉 Processo de extração e limpeza concluído com sucesso!")
    else:
        print("\n💥 Falha no processo de extração e limpeza!")

import pandas as pd
import mysql.connector
import os
import sys
from datetime import datetime
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import DB_CONFIG, DATA_DIR

def criar_tabela(cursor):
    """
    Cria a tabela casos_covid se ela não existir
    """
    try:
        sql_criar_tabela = """
        CREATE TABLE IF NOT EXISTS casos_covid (
            id INT AUTO_INCREMENT PRIMARY KEY,
            city VARCHAR(100) NOT NULL,
            state VARCHAR(50) NOT NULL,
            confirmed INT NOT NULL DEFAULT 0,
            deaths INT NOT NULL DEFAULT 0,
            estimated_population INT NOT NULL DEFAULT 0,
            date DATE NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            INDEX idx_city (city),
            INDEX idx_state (state),
            INDEX idx_date (date),
            INDEX idx_confirmed (confirmed),
            INDEX idx_deaths (deaths)
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci
        """
        cursor.execute(sql_criar_tabela)
        print("✅ Tabela casos_covid criada/verificada com sucesso!")
        return True
    except Exception as e:
        print(f"❌ Erro ao criar tabela: {str(e)}")
        return False

def inserir_dados_mysql():
    """
    Insere os dados limpos no banco de dados MySQL
    """
    print("🚀 Iniciando inserção dos dados no MySQL...")
    
    # Verifica se o arquivo limpo existe
    arquivo_limpo = os.path.join(DATA_DIR, "casos_limpos.csv")
    if not os.path.exists(arquivo_limpo):
        print(f"❌ Arquivo limpo não encontrado: {arquivo_limpo}")
        print("💡 Execute primeiro o script extrair_limpar.py")
        return False
    
    try:
        # Conecta ao MySQL
        print("🔌 Conectando ao MySQL...")
        conexao = mysql.connector.connect(**DB_CONFIG)
        cursor = conexao.cursor()
        
        # Cria a tabela se não existir
        if not criar_tabela(cursor):
            return False
        
        # Verifica se já existem dados
        cursor.execute("SELECT COUNT(*) FROM casos_covid")
        registros_existentes = cursor.fetchone()[0]
        
        if registros_existentes > 0:
            print(f"⚠️  Já existem {registros_existentes} registros na tabela.")
            resposta = input("Deseja limpar a tabela e inserir novos dados? (s/n): ").lower()
            if resposta == 's':
                cursor.execute("TRUNCATE TABLE casos_covid")
                print("🗑️  Tabela limpa!")
            else:
                print("❌ Operação cancelada pelo usuário.")
                return False
        
        # Carrega dados limpos
        print("📊 Carregando dados limpos...")
        df = pd.read_csv(arquivo_limpo)
        df['date'] = pd.to_datetime(df['date'])
        
        # Remove dados duplicados baseado em city, state e date
        df_antes = len(df)
        df = df.drop_duplicates(subset=['city', 'state', 'date'], keep='first')
        df_depois = len(df)
        print(f"🧹 Removidos {df_antes - df_depois} registros duplicados")
        
        print(f"📋 Total de registros para inserir: {len(df):,}")
        
        # Prepara a query de inserção
        sql_inserir = """
        INSERT INTO casos_covid (city, state, confirmed, deaths, estimated_population, date)
        VALUES (%s, %s, %s, %s, %s, %s)
        """
        
        # Insere os dados em lotes para melhor performance
        tamanho_lote = 1000
        total_inseridos = 0
        
        for i in range(0, len(df), tamanho_lote):
            lote = df.iloc[i:i+tamanho_lote]
            dados_lote = []
            
            for _, linha in lote.iterrows():
                dados = (
                    linha['city'],
                    linha['state'],
                    int(linha['confirmed']),
                    int(linha['deaths']),
                    int(linha['estimated_population']),
                    linha['date'].strftime('%Y-%m-%d')
                )
                dados_lote.append(dados)
            
            try:
                cursor.executemany(sql_inserir, dados_lote)
                total_inseridos += len(dados_lote)
                
                # Mostra progresso
                if (i + tamanho_lote) % 10000 == 0 or i + tamanho_lote >= len(df):
                    print(f"📈 Progresso: {total_inseridos:,} / {len(df):,} registros inseridos")
                    
            except mysql.connector.Error as e:
                print(f"⚠️  Erro no lote {i//tamanho_lote + 1}: {e}")
                # Continua com o próximo lote
                continue
        
        # Confirma as alterações
        conexao.commit()
        print(f"\n✅ Dados inseridos com sucesso! Total: {total_inseridos:,} registros")
        
        # Verifica os dados inseridos
        cursor.execute("SELECT COUNT(*) FROM casos_covid")
        total_final = cursor.fetchone()[0]
        print(f"📊 Total de registros na tabela: {total_final:,}")
        
        # Estatísticas básicas
        cursor.execute("SELECT COUNT(DISTINCT city) as total_cidades FROM casos_covid")
        total_cidades = cursor.fetchone()[0]
        print(f"🏙️  Total de cidades: {total_cidades:,}")
        
        cursor.execute("SELECT SUM(confirmed) as total_casos, SUM(deaths) as total_mortes FROM casos_covid")
        totais = cursor.fetchone()
        print(f"🦠 Total de casos: {totais[0]:,}")
        print(f"💀 Total de mortes: {totais[1]:,}")
        
        cursor.close()
        conexao.close()
        
        return True
        
    except mysql.connector.Error as e:
        print(f"❌ Erro MySQL: {str(e)}")
        return False
    except Exception as e:
        print(f"❌ Erro geral: {str(e)}")
        return False

if __name__ == "__main__":
    sucesso = inserir_dados_mysql()
    if sucesso:
        print("\n🎉 Processo de inserção no MySQL concluído com sucesso!")
    else:
        print("\n💥 Falha no processo de inserção no MySQL!")

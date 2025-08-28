import pandas as pd
import mysql.connector
import os
import sys
from datetime import datetime
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter, A4
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import DB_CONFIG, OUTPUTS_DIR, REPORT_TITLE, REPORT_FILENAME, CSV_FILENAME

def conectar_mysql():
    """
    Conecta ao banco de dados MySQL
    """
    try:
        conexao = mysql.connector.connect(**DB_CONFIG)
        cursor = conexao.cursor(dictionary=True)
        return conexao, cursor
    except Exception as e:
        print(f"❌ Erro ao conectar ao MySQL: {str(e)}")
        return None, None

def obter_dados_analise(cursor):
    """
    Obtém todos os dados necessários para a análise
    """
    print("📊 Coletando dados para análise...")
    
    # 1. Total de mortes por cidade
    print("   - Obtendo mortes por cidade...")
    cursor.execute("""
        SELECT city, state, SUM(deaths) as total_deaths, 
               MAX(estimated_population) as populacao_estimada
        FROM casos_covid 
        WHERE deaths > 0
        GROUP BY city, state 
        ORDER BY total_deaths DESC
    """)
    mortes_por_cidade = cursor.fetchall()
    
    # 2. População antes e depois dos casos por cidade
    print("   - Obtendo dados de população...")
    cursor.execute("""
        SELECT city, state, 
               MIN(estimated_population) as populacao_inicial,
               MAX(estimated_population) as populacao_final,
               MAX(confirmed) as total_casos,
               MAX(deaths) as total_mortes
        FROM casos_covid
        GROUP BY city, state
        HAVING populacao_inicial > 0
        ORDER BY total_casos DESC
    """)
    populacao_cidades = cursor.fetchall()
    
    # 3. Cidade com mais casos
    print("   - Identificando cidade com mais casos...")
    cursor.execute("""
        SELECT city, state, MAX(confirmed) as total_casos,
               MAX(estimated_population) as populacao
        FROM casos_covid
        GROUP BY city, state
        ORDER BY total_casos DESC
        LIMIT 1
    """)
    maior_cidade = cursor.fetchone()
    
    # 4. Cidade com menos casos (excluindo cidades sem casos)
    print("   - Identificando cidade com menos casos...")
    cursor.execute("""
        SELECT city, state, MAX(confirmed) as total_casos,
               MAX(estimated_population) as populacao
        FROM casos_covid
        WHERE confirmed > 0
        GROUP BY city, state
        ORDER BY total_casos ASC
        LIMIT 1
    """)
    menor_cidade = cursor.fetchone()
    
    # 5. Estatísticas gerais
    print("   - Obtendo estatísticas gerais...")
    cursor.execute("""
        SELECT 
            COUNT(DISTINCT city) as total_cidades,
            COUNT(DISTINCT state) as total_estados,
            SUM(confirmed) as total_casos,
            SUM(deaths) as total_mortes,
            AVG(estimated_population) as populacao_media
        FROM casos_covid
    """)
    estatisticas_gerais = cursor.fetchone()
    
    return {
        'mortes_por_cidade': mortes_por_cidade,
        'populacao_cidades': populacao_cidades,
        'maior_cidade': maior_cidade,
        'menor_cidade': menor_cidade,
        'estatisticas_gerais': estatisticas_gerais
    }

def criar_relatorio_pdf(dados, caminho_pdf):
    """
    Cria o relatório em PDF
    """
    print("📄 Criando relatório PDF...")
    
    # Configuração do documento
    doc = SimpleDocTemplate(caminho_pdf, pagesize=A4)
    styles = getSampleStyleSheet()
    
    # Estilos personalizados
    titulo_principal = ParagraphStyle(
        'TituloPrincipal',
        parent=styles['Title'],
        fontSize=18,
        spaceAfter=20,
        alignment=1  # Centralizado
    )
    
    titulo_secao = ParagraphStyle(
        'TituloSecao',
        parent=styles['Heading2'],
        fontSize=14,
        spaceAfter=12,
        spaceBefore=20
    )
    
    # Conteúdo do relatório
    conteudo = []
    
    # Título principal
    conteudo.append(Paragraph(REPORT_TITLE, titulo_principal))
    conteudo.append(Spacer(1, 20))
    
    # Data de geração
    data_geracao = datetime.now().strftime("%d/%m/%Y às %H:%M")
    conteudo.append(Paragraph(f"Relatório gerado em: {data_geracao}", styles['Normal']))
    conteudo.append(Spacer(1, 20))
    
    # Estatísticas gerais
    conteudo.append(Paragraph("📊 ESTATÍSTICAS GERAIS", titulo_secao))
    stats = dados['estatisticas_gerais']
    
    tabela_stats = [
        ['Métrica', 'Valor'],
        ['Total de Cidades', f"{stats['total_cidades']:,}"],
        ['Total de Estados', f"{stats['total_estados']:,}"],
        ['Total de Casos', f"{stats['total_casos']:,}"],
        ['Total de Mortes', f"{stats['total_mortes']:,}"],
        ['População Média', f"{stats['populacao_media']:,.0f}"]
    ]
    
    t_stats = Table(tabela_stats, colWidths=[2*inch, 2*inch])
    t_stats.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 12),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
        ('GRID', (0, 0), (-1, -1), 1, colors.black)
    ]))
    conteudo.append(t_stats)
    conteudo.append(Spacer(1, 20))
    
    # Cidade com mais casos
    conteudo.append(Paragraph("🏆 CIDADE COM MAIS CASOS", titulo_secao))
    maior = dados['maior_cidade']
    conteudo.append(Paragraph(
        f"<b>{maior['city']}</b> - {maior['state']}<br/>"
        f"Total de casos: <b>{maior['total_casos']:,}</b><br/>"
        f"População estimada: <b>{maior['populacao']:,}</b>",
        styles['Normal']
    ))
    conteudo.append(Spacer(1, 20))
    
    # Cidade com menos casos
    conteudo.append(Paragraph("🥇 CIDADE COM MENOS CASOS", titulo_secao))
    menor = dados['menor_cidade']
    conteudo.append(Paragraph(
        f"<b>{menor['city']}</b> - {menor['state']}<br/>"
        f"Total de casos: <b>{menor['total_casos']:,}</b><br/>"
        f"População estimada: <b>{menor['populacao']:,}</b>",
        styles['Normal']
    ))
    conteudo.append(Spacer(1, 20))
    
    # Top 20 cidades com mais mortes
    conteudo.append(Paragraph("💀 TOP 20 CIDADES COM MAIS MORTES", titulo_secao))
    
    # Prepara dados para tabela
    dados_tabela = [['Posição', 'Cidade', 'Estado', 'Total Mortes', 'População']]
    
    for i, cidade in enumerate(dados['mortes_por_cidade'][:20], 1):
        dados_tabela.append([
            str(i),
            cidade['city'],
            cidade['state'],
            f"{cidade['total_deaths']:,}",
            f"{cidade['populacao_estimada']:,}"
        ])
    
    t_mortes = Table(dados_tabela, colWidths=[0.5*inch, 1.5*inch, 1*inch, 1*inch, 1*inch])
    t_mortes.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.darkblue),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 10),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.lightblue),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('FONTSIZE', (0, 1), (-1, -1), 8)
    ]))
    conteudo.append(t_mortes)
    conteudo.append(Spacer(1, 20))
    
    # Top 10 cidades com mais casos
    conteudo.append(Paragraph("🦠 TOP 10 CIDADES COM MAIS CASOS", titulo_secao))
    
    dados_casos = [['Posição', 'Cidade', 'Estado', 'Total Casos', 'População']]
    
    for i, cidade in enumerate(dados['populacao_cidades'][:10], 1):
        dados_casos.append([
            str(i),
            cidade['city'],
            cidade['state'],
            f"{cidade['total_casos']:,}",
            f"{cidade['populacao_final']:,}"
        ])
    
    t_casos = Table(dados_casos, colWidths=[0.5*inch, 1.5*inch, 1*inch, 1*inch, 1*inch])
    t_casos.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.darkgreen),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 10),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.lightgreen),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('FONTSIZE', (0, 1), (-1, -1), 8)
    ]))
    conteudo.append(t_casos)
    
    # Gera o PDF
    doc.build(conteudo)
    print(f"✅ PDF gerado com sucesso em: {caminho_pdf}")

def salvar_csv(dados, caminho_csv):
    """
    Salva os dados principais em CSV
    """
    print("📊 Salvando dados em CSV...")
    
    # Dados de mortes por cidade
    df_mortes = pd.DataFrame(dados['mortes_por_cidade'])
    df_mortes.to_csv(caminho_csv, index=False)
    print(f"✅ CSV salvo em: {caminho_csv}")

def gerar_relatorio_completo():
    """
    Função principal para gerar o relatório completo
    """
    print("🚀 Iniciando geração do relatório completo...")
    
    # Conecta ao MySQL
    conexao, cursor = conectar_mysql()
    if not conexao:
        return False
    
    try:
        # Obtém os dados
        dados = obter_dados_analise(cursor)
        
        # Cria os diretórios se não existirem
        os.makedirs(OUTPUTS_DIR, exist_ok=True)
        
        # Gera o PDF
        caminho_pdf = os.path.join(OUTPUTS_DIR, REPORT_FILENAME)
        criar_relatorio_pdf(dados, caminho_pdf)
        
        # Salva o CSV
        caminho_csv = os.path.join(OUTPUTS_DIR, CSV_FILENAME)
        salvar_csv(dados, caminho_csv)
        
        print("\n🎉 Relatório completo gerado com sucesso!")
        print(f"📄 PDF: {caminho_pdf}")
        print(f"📊 CSV: {caminho_csv}")
        
        return True
        
    except Exception as e:
        print(f"❌ Erro ao gerar relatório: {str(e)}")
        return False
    finally:
        if cursor:
            cursor.close()
        if conexao:
            conexao.close()

if __name__ == "__main__":
    sucesso = gerar_relatorio_completo()
    if sucesso:
        print("\n🎉 Processo de geração de relatório concluído com sucesso!")
    else:
        print("\n💥 Falha no processo de geração de relatório!")

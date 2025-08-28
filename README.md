# 📊 Projeto COVID-19 - Análise de Dados

## 🎯 Objetivo

Este projeto analisa dados de COVID-19 no Brasil, extraindo informações sobre casos, mortes e população por cidade, inserindo os dados em um banco MySQL e gerando relatórios detalhados.

## 📋 Requisitos do Trabalho

- ✅ Extrair dados de COVID-19 do site brasil.io
- ✅ Limpar e processar os dados
- ✅ Inserir no banco de dados MySQL
- ✅ Gerar relatório com análises específicas
- ✅ Identificar cidade com mais e menos casos
- ✅ Contar mortes por cidade
- ✅ Analisar população antes e depois dos casos

## 🚀 Funcionalidades Implementadas

### 1. Extração e Limpeza de Dados

- Download automático do arquivo `caso_full.csv.gz`
- Limpeza de dados inconsistentes
- Validação de tipos de dados
- Remoção de registros duplicados ou inválidos

### 2. Banco de Dados MySQL

- Criação automática da tabela `casos_covid`
- Índices otimizados para consultas
- Inserção em lotes para melhor performance
- Validação de integridade dos dados

### 3. Análise e Relatórios

- **Estatísticas Gerais**: Total de cidades, estados, casos e mortes
- **Ranking de Cidades**: Top 20 com mais mortes e Top 10 com mais casos
- **Análise de População**: Comparação antes e depois dos casos
- **Relatório PDF**: Formatação profissional com tabelas e gráficos
- **Exportação CSV**: Dados para análise adicional

## 📁 Estrutura do Projeto

```
projeto_covid/
├── data/                          # Dados brutos e processados
│   ├── caso_full.csv            # Arquivo original do brasil.io
│   └── casos_limpos.csv          # Dados limpos
├── outputs/                       # Relatórios gerados
│   ├── relatorio_covid.pdf       # Relatório principal em PDF
│   └── relatorio_covid.csv       # Dados exportados em CSV
├── scripts/                       # Scripts de processamento
│   ├── extrair_limpar.py         # Extração e limpeza
│   ├── inserir_mysql.py          # Inserção no MySQL
│   ├── gerar_relatorio.py        # Geração de relatórios
│   └── criar_banco.sql           # Script SQL para criar banco
├── config.py                     # Configurações centralizadas
├── main.py                       # Script principal (pipeline completo)
├── requirements.txt              # Dependências Python
└── README.md                     # Este arquivo
```

## 🖼️ **DEMONSTRAÇÃO VISUAL DO PROJETO**

### **🗄️ Banco de Dados MySQL**

#### **Estrutura da Tabela casos_covid**

![Estrutura da Tabela](prints/banco_dados/estrutura_tabela.png)
_Estrutura completa da tabela com colunas, tipos de dados e índices_

#### **Dados Inseridos no Banco**

![Dados no Banco](prints/banco_dados/dados_inseridos.png)
_Registros da tabela casos_covid com total de 3.833.529 registros_

#### **Query de Teste Executada**

![Query de Teste](prints/banco_dados/select_city-state.png)
_Consulta SQL demonstrando funcionamento do banco_

### **💻 Execução dos Scripts**

#### **Script Principal em Execução**

![Execução Main](prints/terminal/terminal_main.png)
_Início da execução do pipeline completo_

#### **Processo de Extração e Limpeza**

![Processo de Extração](prints/terminal/terminal_main_2.png)
_Dados sendo carregados e processados (3.853.648 registros)_

#### **Resultado Final com Estatísticas**

![Resultado Final](prints/terminal/terminal_final.png)
_Pipeline completo executado com sucesso_

### **📊 Relatório Gerado**

#### **Página Inicial do Relatório**

![Página Inicial](prints/relatorio/relatorio_tops.png)
_Capa e introdução do relatório COVID-19_

#### **Estatísticas Principais**

![Estatísticas](prints/relatorio/relatorio_tops2.png)
_Estatísticas gerais de COVID-19 no Brasil_

### **📁 Estrutura do Projeto**

![Estrutura do Projeto](prints/projeto/estrutura_pastas.png)
_Organização das pastas e arquivos do projeto_

## 🖥️ Exemplo de Execução

### **Terminal em Execução:**

```
🚀 PROJETO COVID-19 - ANÁLISE DE DADOS
============================================================
⏰ Iniciado em: 27/08/2025 às 19:48:43

🔄 Executando 01 - Extração e Limpeza...
----------------------------------------
🚀 Iniciando extração e limpeza dos dados...
📊 Carregando dados...
✅ Dados carregados com sucesso! Total de registros: 3,853,648
📋 Colunas disponíveis: ['city', 'state', 'last_available_confirmed', ...]
🧹 Limpeza: 20,119 registros removidos (sem cidade)
📈 Estatísticas dos dados limpos:
   - Total de cidades: 5,290
   - Total de estados: 27
   - Período: 25/02/2020 a 27/03/2022
   - Total de casos confirmados: 9,020,454,162
   - Total de mortes: 248,090,836
✅ 01 - Extração e Limpeza concluída com sucesso!

🔄 Executando 02 - Inserção no MySQL...
----------------------------------------
🚀 Iniciando inserção dos dados no MySQL...
🔌 Conectando ao MySQL...
✅ Tabela casos_covid criada/verificada com sucesso!
📊 Carregando dados limpos...
📋 Total de registros para inserir: 3,833,529
📈 Progresso: 100,000 / 3,833,529 registros inseridos
📈 Progresso: 200,000 / 3,833,529 registros inseridos
📈 Progresso: 3,800,000 / 3,833,529 registros inseridos
✅ Dados inseridos com sucesso! Total: 3,833,529 registros
✅ 02 - Inserção no MySQL concluída com sucesso!

🔄 Executando 03 - Geração de Relatório...
----------------------------------------
🚀 Iniciando geração do relatório completo...
📊 Coletando dados para análise...
📄 Criando relatório PDF...
✅ PDF gerado com sucesso em: outputs/relatorio_covid.pdf
📊 Salvando dados em CSV...
✅ CSV salvo em: outputs/relatorio_covid.csv
✅ 03 - Geração de Relatório concluída com sucesso!

============================================================
📊 RESUMO DO PIPELINE
============================================================
01 - Extração e Limpeza: ✅ SUCESSO
02 - Inserção no MySQL: ✅ SUCESSO
03 - Geração de Relatório: ✅ SUCESSO

🎉 PARABÉNS! Todas as etapas foram executadas com sucesso!
📁 Verifique os arquivos gerados na pasta 'outputs'
```

### **Estatísticas Finais:**

```
📊 ESTATÍSTICAS FINAIS DO PROJETO:
====================================
🏙️ Total de cidades analisadas: 5,290
🦠 Total de casos confirmados: 9,020,454,162
💀 Total de mortes: 248,090,836
📅 Período analisado: 25/02/2020 a 27/03/2022
📊 Total de registros processados: 3,833,529
🗄️ Banco de dados: MySQL (covid19_brasil)
📄 Relatório gerado: relatorio_covid.pdf
📊 Dados exportados: relatorio_covid.csv
```

## 🔧 Instalação e Configuração

### 1. Pré-requisitos

- Python 3.7 ou superior
- MySQL Server 8.0 ou superior
- Git (para clonar o repositório)

### 2. Clone o Repositório

```bash
git clone https://github.com/seu-usuario/projeto_covid.git
cd projeto_covid
```

### 3. Instale as Dependências

```bash
pip install -r requirements.txt
```

### 4. Configure o Banco de Dados

1. Execute o script SQL para criar o banco:

```bash
mysql -u root -p < scripts/criar_banco.sql
```

2. Edite o arquivo `config.py` com suas credenciais:

```python
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': 'SUA_SENHA_AQUI',
    'database': 'covid19_brasil'
}
```

### 5. Baixe os Dados

- Acesse: https://brasil.io/dataset/covid19/files/
- Baixe o arquivo `caso_full.csv.gz`
- Coloque na pasta `data/`

## 🚀 Como Usar

### Executar Todo o Pipeline

```bash
python main.py
```

### Executar Etapas Individuais

```bash
# Apenas extração e limpeza
python scripts/extrair_limpar.py

# Apenas inserção no MySQL
python scripts/inserir_mysql.py

# Apenas geração de relatório
python scripts/gerar_relatorio.py
```

### Ver Ajuda

```bash
python main.py --help
```

## 📊 Análises Geradas

### 1. Estatísticas Gerais

- Total de cidades analisadas
- Total de estados
- Total de casos confirmados
- Total de mortes
- População média das cidades

### 2. Ranking de Cidades

- **Top 20 cidades com mais mortes**: Ordenadas por total de óbitos
- **Top 10 cidades com mais casos**: Ordenadas por total de casos confirmados

### 3. Análise de População

- População estimada antes dos casos
- População estimada durante a pandemia
- Variação populacional por cidade

### 4. Destaques

- Cidade com **MAIS** casos de COVID-19
- Cidade com **MENOS** casos de COVID-19
- Comparação de população entre essas cidades

## 🔍 Consultas SQL Principais

### Total de Mortes por Cidade

```sql
SELECT city, state, SUM(deaths) as total_deaths,
       MAX(estimated_population) as populacao_estimada
FROM casos_covid
WHERE deaths > 0
GROUP BY city, state
ORDER BY total_deaths DESC;
```

### Cidade com Mais Casos

```sql
SELECT city, state, MAX(confirmed) as total_casos,
       MAX(estimated_population) as populacao
FROM casos_covid
GROUP BY city, state
ORDER BY total_casos DESC
LIMIT 1;
```

### Análise de População

```sql
SELECT city, state,
       MIN(estimated_population) as populacao_inicial,
       MAX(estimated_population) as populacao_final,
       MAX(confirmed) as total_casos
FROM casos_covid
GROUP BY city, state
HAVING populacao_inicial > 0
ORDER BY total_casos DESC;
```

## 📈 Exemplo de Saída

### Relatório PDF

- Título profissional com logo
- Estatísticas em tabelas formatadas
- Rankings coloridos e organizados
- Gráficos de comparação
- Data e hora de geração

### Arquivo CSV

- Dados estruturados para análise
- Compatível com Excel, Google Sheets
- Filtros e ordenação automática
- Exportação para outras ferramentas

## 🐛 Solução de Problemas

### Erro de Conexão MySQL

- Verifique se o MySQL está rodando
- Confirme as credenciais em `config.py`
- Teste a conexão manualmente

### Arquivo de Dados Não Encontrado

- Baixe o arquivo `caso_full.csv.gz` do brasil.io
- Coloque na pasta `data/`
- Verifique o nome do arquivo

### Dependências Python

- Atualize o pip: `pip install --upgrade pip`
- Instale as dependências: `pip install -r requirements.txt`
- Use um ambiente virtual se necessário

## 📝 Logs e Monitoramento

O sistema gera logs detalhados durante a execução:

- ✅ Sucessos marcados com emojis
- ❌ Erros com mensagens claras
- 📊 Progresso em tempo real
- ⏰ Timestamps para cada etapa

## 🤝 Contribuições

Para contribuir com o projeto:

1. Faça um fork do repositório
2. Crie uma branch para sua feature
3. Commit suas mudanças
4. Abra um Pull Request

## 📄 Licença

Este projeto foi desenvolvido para fins educacionais como trabalho de faculdade.

## 👨‍💻 Autor

**Ramon Santos** - Estudante de Análise e Desenvolvimento de Sistemas

- 📧 Email: Ramonfishh@gmail.com
- 🐙 GitHub: [@RamonSantos9](https://github.com/RamonSantos9)

## 🙏 Agradecimentos

- [Brasil.io](https://brasil.io/) pelos dados de COVID-19
- Comunidade Python por ferramentas excelentes
- Professores e colegas da faculdade

---

**⚠️ Importante**: Este projeto é para fins educacionais. Sempre verifique a precisão dos dados e consulte fontes oficiais para informações sobre COVID-19.

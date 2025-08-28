# Configurações do projeto COVID-19
import os

# Configurações do banco de dados
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': 'root',
    'database': 'covid19_brasil'
}

# Caminhos dos arquivos
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, 'data')
OUTPUTS_DIR = os.path.join(BASE_DIR, 'outputs')

# URLs dos dados
COVID_DATA_URL = "https://brasil.io/dataset/covid19/files/"

# Configurações do relatório
REPORT_TITLE = "Relatório COVID-19 no Brasil"
REPORT_FILENAME = "relatorio_covid.pdf"
CSV_FILENAME = "relatorio_covid.csv"

# 📄 PASTA DE SAÍDAS - PROJETO COVID-19

## 📋 **DESCRIÇÃO:**

Esta pasta contém os relatórios e arquivos gerados pelo projeto COVID-19.

## 📁 **ARQUIVOS GERADOS:**

### **1. relatorio_covid.pdf**
- **Geração:** Script `gerar_relatorio.py`
- **Tamanho:** ~2-5 MB
- **Conteúdo:** Relatório completo em PDF
- **Status:** ⚠️ Arquivo grande - não versionado no Git

### **2. relatorio_covid.csv**
- **Geração:** Script `gerar_relatorio.py`
- **Tamanho:** ~1-3 MB
- **Conteúdo:** Dados exportados para análise
- **Status:** ⚠️ Arquivo grande - não versionado no Git

## 🚀 **COMO GERAR OS RELATÓRIOS:**

### **Executar Projeto Completo:**
```bash
python main.py
```

### **Executar Apenas Relatório:**
```bash
python scripts/gerar_relatorio.py
```

## 📊 **CONTEÚDO DOS RELATÓRIOS:**

### **PDF - relatorio_covid.pdf:**
- 📊 Estatísticas gerais de COVID-19
- 🏆 Ranking das cidades com mais casos
- 💀 Ranking das cidades com mais mortes
- 📈 Análise populacional
- 📋 Tabelas organizadas

### **CSV - relatorio_covid.csv:**
- Dados estruturados para Excel
- Compatível com Google Sheets
- Filtros e ordenação automática
- Análise adicional

## 📏 **LIMITAÇÕES DO GITHUB:**

- **Arquivos > 50 MB:** Não recomendados
- **Arquivos > 100 MB:** Bloqueados
- **Solução:** Relatórios não são versionados, mas ficam na máquina local

## ✅ **ESTRUTURA FINAL:**

```
outputs/
├── README_OUTPUTS.md        # Este arquivo
├── relatorio_covid.pdf      # Relatório PDF (não versionado)
└── relatorio_covid.csv      # Dados CSV (não versionado)
```

---

**💡 DICA:** Execute o projeto para gerar os relatórios automaticamente!

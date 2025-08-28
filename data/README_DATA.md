# 📊 PASTA DE DADOS - PROJETO COVID-19

## 📋 **DESCRIÇÃO:**

Esta pasta contém os dados necessários para executar o projeto COVID-19.

## 📁 **ARQUIVOS NECESSÁRIOS:**

### **1. caso_full.csv.gz**

- **Fonte:** brasil.io (https://brasil.io/dataset/covid19/files/)
- **Tamanho:** ~88 MB
- **Conteúdo:** Dados brutos de COVID-19 por cidade/estado
- **Status:** ⚠️ Arquivo grande - não versionado no Git

### **2. casos_limpos.csv**

- **Geração:** Script `extrair_limpar.py`
- **Tamanho:** ~151 MB
- **Conteúdo:** Dados limpos e processados
- **Status:** ⚠️ Arquivo grande - não versionado no Git

## 🚀 **COMO OBTER OS DADOS:**

### **Opção 1: Download Manual**

1. Acesse: https://brasil.io/dataset/covid19/files/
2. Baixe: `caso_full.csv.gz`
3. Coloque na pasta `data/` sem extrair o arquivo

### **Opção 2: Executar Script**

```bash
python main.py
```

O script irá processar e gerar os arquivos necessários.

## 📏 **LIMITAÇÕES DO GITHUB:**

- **Arquivos > 50 MB:** Não recomendados
- **Arquivos > 100 MB:** Bloqueados
- **Solução:** Dados não são versionados, mas ficam na máquina local

## ✅ **ESTRUTURA FINAL:**

```
data/
├── README_DATA.md          # Este arquivo
├── caso_full.csv.gz        # Dados brutos (não versionado)
└── casos_limpos.csv        # Dados limpos (não versionado)
```

---

**💡 DICA:** Execute o projeto primeiro para gerar os arquivos necessários!

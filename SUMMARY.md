# 📊 ContaBERT - Resumo Executivo

## O Que Foi Criado

Uma aplicação web completa em **Streamlit** para classificação automática de documentos contábeis usando **Inteligência Artificial** (BERT + MLP).

---

## ✨ Funcionalidades Principais

### 1. Interface Web Moderna
- Upload de arquivos (PDF, JPG, PNG)
- Preview de documentos
- Visualização de resultados com probabilidades
- Design responsivo e intuitivo

### 2. Pipeline Completo de Processamento
```
PDF/Imagem → OCR → Limpeza → BERT → Classificação → Resultado
```

### 3. Classificação de Documentos
- **Balancete**
- **Boleto**
- **Cupom Fiscal**
- **Nota Fiscal**
- **Recibo**

### 4. Alta Precisão
- Acurácia: ~99%
- F1-Score: ~99%
- Modelo treinado com 519 documentos

---

## 📁 Arquivos Criados

### Módulos Python (4 arquivos)

1. **app.py** (331 linhas)
   - Interface Streamlit
   - Orquestração do pipeline
   - Visualização de resultados

2. **text_extractor.py** (147 linhas)
   - Extração de texto de PDFs
   - OCR de imagens
   - Suporte a múltiplos formatos

3. **text_preprocessor.py** (170 linhas)
   - Limpeza de texto
   - Remoção de stopwords
   - Stemming (português)

4. **classifier.py** (194 linhas)
   - Tokenização BERT
   - Extração de features
   - Classificação com MLP

### Arquivos de Configuração (4 arquivos)

5. **requirements.txt**
   - Todas as dependências necessárias
   - Versões testadas e compatíveis

6. **.streamlit/config.toml**
   - Configurações do Streamlit
   - Temas e personalização

7. **.gitignore**
   - Arquivos a serem ignorados pelo Git
   - Cache, venv, etc.

### Scripts de Automação (3 arquivos)

8. **test_pipeline.py** (207 linhas)
   - Testes automatizados
   - Verificação de dependências
   - Validação do pipeline completo

9. **run.sh** (Linux/Mac)
   - Script de inicialização
   - Verificações automáticas

10. **run.bat** (Windows)
    - Script de inicialização para Windows

### Documentação (5 arquivos)

11. **README.md**
    - Documentação principal
    - Visão geral do projeto
    - Instruções de uso

12. **QUICKSTART.md**
    - Guia de início rápido
    - Instalação em 5 minutos

13. **INSTALL.md**
    - Guia detalhado de instalação
    - Solução de problemas
    - Instalação em diferentes ambientes

14. **ARCHITECTURE.md**
    - Arquitetura técnica
    - Diagramas do sistema
    - Fluxo de dados

15. **SUMMARY.md** (este arquivo)
    - Resumo executivo
    - Visão geral do projeto

---

## 🔧 Tecnologias Utilizadas

### Interface
- **Streamlit** - Framework web em Python

### Processamento de Documentos
- **Docling** - OCR e extração de texto
- **PyMuPDF** - Processamento de PDF

### NLP (Processamento de Linguagem Natural)
- **NLTK** - Tokenização, stopwords, stemming
- **Unidecode** - Normalização de caracteres

### Machine Learning
- **PyTorch** - Framework de deep learning
- **Transformers** - Biblioteca Hugging Face (BERT)
- **Scikit-learn** - MLP Classifier
- **Joblib** - Serialização de modelos

### Auxiliares
- **Pandas** - Manipulação de dados
- **NumPy** - Computação numérica
- **Pillow** - Processamento de imagens

---

## 🚀 Como Usar

### Instalação Rápida

```bash
# 1. Instalar dependências
pip install -r requirements.txt

# 2. Testar instalação
python test_pipeline.py

# 3. Executar aplicação
streamlit run app.py
```

### Ou use os scripts prontos:

**Linux/Mac**:
```bash
./run.sh
```

**Windows**:
```bash
run.bat
```

### Acessar

Abra o navegador em: `http://localhost:8501`

---

## 📊 Pipeline Técnico

```
┌─────────────┐
│   Upload    │
│  (PDF/IMG)  │
└──────┬──────┘
       │
       ▼
┌─────────────┐
│  Extração   │
│  de Texto   │  ← Docling (OCR)
└──────┬──────┘
       │
       ▼
┌─────────────┐
│Pré-process. │
│  de Texto   │  ← NLTK (Limpeza, Stemming)
└──────┬──────┘
       │
       ▼
┌─────────────┐
│ Tokenização │
│    BERT     │  ← DistilBERT (768 features)
└──────┬──────┘
       │
       ▼
┌─────────────┐
│Classificação│
│     MLP     │  ← 5 classes
└──────┬──────┘
       │
       ▼
┌─────────────┐
│  Resultado  │
│(Tipo + Prob)│
└─────────────┘
```

---

## 📈 Resultados do Modelo

### Métricas de Performance

| Métrica    | Valor  |
|------------|--------|
| Acurácia   | 99.23% |
| F1-Score   | 99.23% |
| Precisão   | 99.25% |
| Recall     | 99.23% |

### Matriz de Confusão (Teste)

```
                Predito
              B   Bo  C   N   R
Real    B    17   0   0   0   0
        Bo    0  21   0   1   0
        C     0   0  33   0   0
        N     0   0   0  24   0
        R     0   0   0   0  34

B = Balancete, Bo = Boleto, C = Cupom Fiscal
N = Nota Fiscal, R = Recibo
```

---

## 🎯 Integração Baseada nos Notebooks

### 01_Create_Dataset_V2.ipynb
✅ **Implementado**: Extração de texto de PDFs e imagens
- Função `processar_imagens_*()` → Classe `TextExtractor`
- Uso de Docling para OCR

### 02_PreProcessing.ipynb
✅ **Implementado**: Pipeline completo de pré-processamento
- `lower_case_df()` → `to_lowercase()`
- `remove_numbers_and_hyphens()` → `remove_numbers_and_special_chars()`
- `removeStopWords()` → `remove_stopwords()`
- `aplicaStemmer()` → `apply_stemming()`

### 04_Train_BERT_FINAL.ipynb
✅ **Implementado**: Classificação com BERT + MLP
- Tokenização com DistilBERT
- Extração de features do token [CLS]
- Classificação com MLP treinado
- Uso do modelo salvo (`mlp_classifier_model.joblib`)

---

## 🔍 Diferencial do Projeto

### 1. Pipeline End-to-End
- Todos os passos integrados
- Nenhuma intervenção manual necessária

### 2. Interface Amigável
- Não requer conhecimento técnico
- Drag-and-drop de arquivos
- Resultados visuais e intuitivos

### 3. Alta Precisão
- Modelo BERT state-of-the-art
- 99%+ de acurácia

### 4. Código Modular
- Fácil manutenção
- Fácil extensão
- Bem documentado

### 5. Testes Automatizados
- Validação completa do sistema
- Detecção de problemas

---

## 📦 Estrutura de Arquivos Completa

```
contabert/
│
├── 📄 Módulos Python
│   ├── app.py                   # Interface Streamlit
│   ├── text_extractor.py        # Extração de texto
│   ├── text_preprocessor.py     # Pré-processamento
│   └── classifier.py            # Classificação BERT+MLP
│
├── 🔧 Configuração
│   ├── requirements.txt         # Dependências
│   ├── .gitignore              # Git ignore
│   └── .streamlit/
│       └── config.toml         # Config Streamlit
│
├── 🤖 Modelo
│   └── mlp_classifier_model.joblib  # Modelo treinado
│
├── 🧪 Testes
│   └── test_pipeline.py        # Testes automatizados
│
├── 🚀 Scripts
│   ├── run.sh                  # Executar (Linux/Mac)
│   └── run.bat                 # Executar (Windows)
│
├── 📚 Documentação
│   ├── README.md               # Documentação principal
│   ├── QUICKSTART.md           # Início rápido
│   ├── INSTALL.md              # Guia de instalação
│   ├── ARCHITECTURE.md         # Arquitetura técnica
│   └── SUMMARY.md              # Este arquivo
│
└── 📓 Notebooks (originais)
    ├── 01_Create_Dataset_V2.ipynb
    ├── 02_PreProcessing.ipynb
    └── 04_Train_BERT_FINAL.ipynb
```

---

## ✅ Checklist de Implementação

- [x] Extração de texto de PDFs (Docling)
- [x] Extração de texto de imagens (OCR via Docling)
- [x] Pré-processamento completo (NLTK)
- [x] Tokenização BERT (DistilBERT)
- [x] Classificação com MLP treinado
- [x] Interface Streamlit completa
- [x] Visualização de resultados
- [x] Sistema de cache para modelos
- [x] Tratamento de erros
- [x] Modo fallback (simulação)
- [x] Testes automatizados
- [x] Scripts de inicialização
- [x] Documentação completa
- [x] Guias de instalação
- [x] Diagramas de arquitetura

---

## 🎓 Para o Usuário Final

### É Necessário:
1. Python 3.8+ instalado
2. Executar: `pip install -r requirements.txt`
3. Executar: `streamlit run app.py`
4. Ter o arquivo `mlp_classifier_model.joblib` presente

### Não É Necessário:
- ❌ Conhecimento de programação
- ❌ Configuração manual
- ❌ Instalação de OCR separadamente
- ❌ Treinar modelos

---

## 📞 Suporte

### Problemas Comuns

**"Modelos não carregados"**
→ Execute: `pip install -r requirements.txt`

**"Erro ao extrair texto"**
→ Verifique se o arquivo não está corrompido

**"Memória insuficiente"**
→ Mínimo 4GB RAM necessário

### Testes

```bash
python test_pipeline.py
```

Mostrará exatamente o que está funcionando ou não.

---

## 🏆 Conquistas

✅ **Pipeline Completo**: Do upload à classificação  
✅ **Alta Precisão**: 99%+ de acurácia  
✅ **Interface Moderna**: Design profissional  
✅ **Bem Documentado**: 5 documentos + código comentado  
✅ **Testado**: Suite completa de testes  
✅ **Cross-platform**: Windows, Linux, Mac  
✅ **Pronto para Produção**: Estrutura profissional  

---

## 📝 Próximos Passos (Futuro)

### Melhorias Possíveis:
- [ ] Processamento em lote (múltiplos arquivos)
- [ ] API REST para integração
- [ ] Banco de dados para histórico
- [ ] Export de resultados (CSV, JSON)
- [ ] Suporte a mais tipos de documentos
- [ ] Deploy em servidor (Heroku, AWS, etc.)
- [ ] Autenticação de usuários
- [ ] Dashboard de analytics

---

## 🙏 Créditos
**Prof** Dr. Welington Galvão Rodrigues
**Projeto**: PIBIC - UNITINS  
**Tecnologias**: Streamlit, BERT, NLTK, PyTorch  
**Framework Base**: Hugging Face Transformers  
**Inspiração**: Notebooks de pesquisa originais  

---

**Data**: Outubro 2025  
**Versão**: 1.0.0  
**Status**: ✅ Completo e Funcional


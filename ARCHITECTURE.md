# 🏗️ Arquitetura do ContaBERT

## Visão Geral

ContaBERT é um sistema de classificação de documentos contábeis que combina técnicas de OCR, processamento de linguagem natural e aprendizado profundo.

## Diagrama do Sistema

```
┌─────────────────────────────────────────────────────────────────┐
│                        ContaBERT                                 │
│                 Classificador de Documentos                      │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                    Interface Streamlit                           │
│  • Upload de arquivos (PDF, JPG, PNG)                           │
│  • Visualização de documentos                                   │
│  • Exibição de resultados                                       │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                Pipeline de Processamento                         │
└─────────────────────────────────────────────────────────────────┘
        │                  │                  │
        ▼                  ▼                  ▼
┌──────────────┐  ┌──────────────┐  ┌──────────────┐
│   Extração   │  │Pré-process.  │  │Classificação │
│   de Texto   │→ │   de Texto   │→ │  BERT + MLP  │
└──────────────┘  └──────────────┘  └──────────────┘
```

## Componentes Principais

### 1. Interface (app.py)

**Responsabilidades**:
- Gerenciar interface do usuário
- Receber uploads de arquivos
- Orquestrar o pipeline de processamento
- Exibir resultados

**Tecnologias**:
- Streamlit
- Pillow (para preview de imagens)
- Pandas (para exibição de dados)

**Fluxo**:
1. Usuário faz upload de arquivo
2. Preview do arquivo é exibido
3. Botão "Classificar" aciona pipeline
4. Resultados são exibidos com probabilidades

---

### 2. Extração de Texto (text_extractor.py)

**Responsabilidades**:
- Extrair texto de PDFs
- Extrair texto de imagens via OCR
- Normalizar saída de texto

**Tecnologias**:
- Docling (OCR e conversão de documentos)
- PyMuPDF (processamento de PDF)
- Docling Core (núcleo de processamento)

**Métodos Principais**:
- `extract_text_from_pdf()`: Processa PDFs
- `extract_text_from_image()`: Processa imagens
- `extract_text()`: Interface unificada

**Exemplo de Uso**:
```python
extractor = TextExtractor()
texto = extractor.extract_text(arquivo_bytes, tipo='pdf')
```

---

### 3. Pré-processamento (text_preprocessor.py)

**Responsabilidades**:
- Normalizar texto (lowercase)
- Remover ruído (números, símbolos)
- Remover stopwords
- Aplicar stemming

**Tecnologias**:
- NLTK (Natural Language Toolkit)
- RSLP Stemmer (específico para português)

**Pipeline de Processamento**:
```
Texto Original
    ↓
Lowercase: "RECIBO N° 123" → "recibo n° 123"
    ↓
Limpeza: "recibo n° 123" → "recibo"
    ↓
Remove Stopwords: "recibo de pagamento" → "recibo pagamento"
    ↓
Stemming: "recibo pagamento" → "recib pag"
    ↓
Texto Processado
```

**Exemplo de Uso**:
```python
preprocessor = TextPreprocessor()
resultado = preprocessor.preprocess(texto)
texto_limpo = resultado['texto_processado']
```

---

### 4. Classificação (classifier.py)

**Responsabilidades**:
- Tokenizar texto para BERT
- Extrair features usando BERT
- Classificar usando MLP treinado
- Retornar probabilidades

**Tecnologias**:
- Transformers (Hugging Face)
- DistilBERT (modelo BERT otimizado)
- PyTorch (backend de deep learning)
- Scikit-learn (MLP Classifier)

**Arquitetura do Modelo**:
```
Texto Pré-processado
    ↓
BERT Tokenizer (DistilBERT)
    ↓
Input IDs + Attention Mask
    ↓
BERT Model (768 features)
    ↓
[CLS] Token Features
    ↓
MLP Classifier
    ↓
Softmax (5 classes)
    ↓
Probabilidades
```

**Classes Suportadas**:
1. Balancete
2. Boleto
3. Cupom Fiscal
4. Nota Fiscal
5. Recibo

**Exemplo de Uso**:
```python
classifier = DocumentClassifier()
resultado = classifier.predict(texto_processado)
print(f"Classe: {resultado['classe_predita']}")
print(f"Confiança: {resultado['confianca']:.2%}")
```

---

## Fluxo de Dados Completo

### Entrada: Documento (PDF ou Imagem)

```python
# 1. Upload do arquivo
arquivo = st.file_uploader("Upload", type=['pdf', 'jpg', 'png'])

# 2. Extração de texto
extractor = TextExtractor()
texto_bruto = extractor.extract_text(arquivo.getvalue(), 'pdf')
# Saída: "RECIBO N° 12345\nValor: R$ 1.500,00\n..."

# 3. Pré-processamento
preprocessor = TextPreprocessor()
resultado_prep = preprocessor.preprocess(texto_bruto)
texto_processado = resultado_prep['texto_processado']
# Saída: "recib val"

# 4. Classificação
classifier = DocumentClassifier()
resultado = classifier.predict(texto_processado)
# Saída: {
#   'classe_predita': 'recibo',
#   'confianca': 0.95,
#   'probabilidades': {
#     'recibo': 0.95,
#     'boleto': 0.03,
#     'nota_fiscal': 0.01,
#     'cupom_fiscal': 0.005,
#     'balancete': 0.005
#   }
# }
```

---

## Modelo de Machine Learning

### Arquitetura BERT + MLP

**BERT (DistilBERT)**:
- Versão: distilbert-base-uncased
- Parâmetros: ~66M
- Dimensão de saída: 768 features
- Função: Extração de embeddings semânticos

**MLP Classifier** (sklearn.neural_network.MLPClassifier):
- Input: 768 features do BERT
- Camadas: Configuradas durante treinamento
- Output: 5 classes (softmax)
- Função: Classificação final
- Biblioteca: Scikit-learn

### Treinamento

O modelo foi treinado conforme descrito em `04_Train_BERT_FINAL.ipynb`:

1. **Dataset**: 519 documentos contábeis
2. **Split**: 75% treino / 25% teste
3. **Métricas**:
   - Acurácia: ~99%
   - F1-Score: ~99%
   - Precisão: ~99%
   - Recall: ~99%

---

## Otimizações e Cache

### Streamlit Cache

```python
@st.cache_resource
def load_models():
    """Carrega modelos apenas uma vez"""
    extractor = TextExtractor()
    preprocessor = TextPreprocessor()
    classifier = DocumentClassifier()
    return extractor, preprocessor, classifier
```

**Benefícios**:
- Modelos carregados uma única vez
- Redução no tempo de inicialização
- Melhor experiência do usuário

---

## Tratamento de Erros

### Níveis de Fallback

1. **Modo Completo**: Todos os modelos funcionando
2. **Modo Parcial**: Sem OCR (apenas texto puro)
3. **Modo Simulado**: Classificação simulada

```python
try:
    # Tentar pipeline completo
    resultado = pipeline_completo(arquivo)
except DoclingError:
    # Fallback sem OCR
    resultado = pipeline_sem_ocr(arquivo)
except ModelError:
    # Fallback simulado
    resultado = classificacao_simulada()
```

---

## Performance

### Benchmarks

- **Upload**: < 1s
- **Extração OCR**: 2-5s (depende do documento)
- **Pré-processamento**: < 0.5s
- **BERT (primeira vez)**: 30-60s (download de modelos)
- **BERT (subsequente)**: 3-5s
- **Classificação MLP**: < 0.1s

**Total por documento**: ~5-10s (após inicialização)

---

## Segurança e Privacidade

### Dados do Usuário

- Arquivos processados em memória
- Nenhum dado persistido em disco
- Nenhum envio para servidores externos (exceto download de modelos)

### Validações

- Verificação de tipo de arquivo
- Limite de tamanho (10MB)
- Sanitização de input

---

## Escalabilidade

### Limitações Atuais

- Processamento síncrono
- Um documento por vez
- Memória limitada pelo sistema

### Melhorias Futuras

- Processamento em lote
- Filas de processamento
- API REST para integração
- Database para histórico
- Multi-threading

---

## Dependências Externas

### Críticas (Obrigatórias)

- Streamlit: Interface web
- PyTorch: Backend de ML
- Transformers: Modelos BERT
- Scikit-learn: Classificador MLP
- NLTK: Processamento de texto

### Opcionais

- Docling: OCR e extração de PDF
- PyMuPDF: Processamento alternativo de PDF

---

## Monitoramento e Logs

### Logs do Sistema

```python
# Níveis de log
DEBUG: Detalhes de processamento
INFO: Eventos principais
WARNING: Problemas não-críticos
ERROR: Erros de processamento
```

### Métricas Rastreadas

- Tempo de processamento
- Taxa de sucesso/falha
- Distribuição de classes preditas
- Confiança média das predições

---

## Desenvolvimento e Testes

### Estrutura de Testes

```
test_pipeline.py
├── test_imports()          # Verifica dependências
├── test_nltk_data()        # Verifica dados NLTK
├── test_custom_modules()   # Testa módulos personalizados
├── test_model_file()       # Verifica modelo MLP
├── test_preprocessor()     # Testa pré-processamento
└── test_full_pipeline()    # Teste end-to-end
```

### Executar Testes

```bash
python test_pipeline.py
```

---

## Referências

- [Notebook de Criação de Dataset](01_Create_Dataset_V2.ipynb)
- [Notebook de Pré-processamento](02_PreProcessing.ipynb)
- [Notebook de Treinamento BERT](04_Train_BERT_FINAL.ipynb)
- [Documentação Streamlit](https://docs.streamlit.io)
- [Documentação Transformers](https://huggingface.co/docs/transformers)
- [Paper BERT Original](https://arxiv.org/abs/1810.04805)
- [Paper DistilBERT](https://arxiv.org/abs/1910.01108)

---

**Desenvolvido para**: PIBIC - UNITINS  
**Tecnologias**: Python, Streamlit, BERT, NLTK, PyTorch  
**Versão**: 1.0.0


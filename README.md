# ContaBERT - Classificador de Documentos Contábeis

Uma aplicação Streamlit para classificação automática de documentos contábeis utilizando inteligência artificial.

## 🚀 Funcionalidades

- **Upload de Documentos**: Suporte para arquivos JPG, PNG e PDF
- **Classificação Automática**: Identificação de tipos de documentos contábeis
- **Interface Intuitiva**: Design moderno e responsivo
- **Visualização**: Preview dos documentos carregados
- **Histórico**: Registro de classificações realizadas

## 📋 Tipos de Documentos Suportados

- 📄 Boletos
- 🧾 Notas Fiscais
- 📋 Recibos
- 📊 Relatórios Contábeis
- 📝 Contratos
- 🏦 Extratos Bancários

## 🛠️ Instalação

### Pré-requisitos
- Python 3.8 ou superior
- pip (gerenciador de pacotes Python)

### Passos de Instalação

1. Clone o repositório:
```bash
git clone <url-do-repositorio>
cd contabert
```

2. Crie um ambiente virtual (recomendado):
```bash
python -m venv venv
source venv/bin/activate  # No Windows: venv\Scripts\activate
```

3. Instale as dependências:
```bash
pip install -r requirements.txt
```

4. Certifique-se de que o modelo MLP está presente:
```bash
# O arquivo mlp_classifier_model.joblib deve estar na raiz do projeto
ls mlp_classifier_model.joblib
```

5. Execute a aplicação:
```bash
streamlit run app.py
```

6. Acesse no navegador:
```
http://localhost:8501
```

## 📁 Estrutura do Projeto

```
contabert/
├── app.py                          # Aplicação principal Streamlit
├── text_extractor.py               # Módulo de extração de texto (PDF/imagens)
├── text_preprocessor.py            # Módulo de pré-processamento de texto
├── classifier.py                   # Módulo de classificação BERT + MLP
├── mlp_classifier_model.joblib     # Modelo MLP treinado
├── requirements.txt                # Dependências do projeto
├── README.md                       # Documentação
├── .streamlit/
│   └── config.toml                 # Configurações do Streamlit
├── 01_Create_Dataset_V2.ipynb      # Notebook de criação de dataset
├── 02_PreProcessing.ipynb          # Notebook de pré-processamento
└── 04_Train_BERT_FINAL.ipynb       # Notebook de treinamento do modelo
```

## 🔧 Desenvolvimento

### Status Atual
- ✅ Interface de usuário implementada
- ✅ Sistema de upload de arquivos
- ✅ Visualização de documentos
- ✅ Extração de texto de PDFs e imagens (docling)
- ✅ Pré-processamento de texto (NLTK)
- ✅ Modelo BERT + MLP integrado
- ✅ Pipeline completo de classificação

### Funcionalidades Implementadas

#### 1. Extração de Texto (`text_extractor.py`)
- Suporte para PDFs usando `docling`
- Suporte para imagens (JPG, PNG) usando OCR via `docling`
- Processamento de arquivos em bytes

#### 2. Pré-processamento (`text_preprocessor.py`)
- Conversão para minúsculas
- Remoção de números e caracteres especiais
- Remoção de stopwords em português
- Aplicação de stemming (RSLP)
- Extração de palavras únicas

#### 3. Classificação (`classifier.py`)
- Tokenização com BERT (DistilBERT)
- Extração de features usando BERT (768 dimensões)
- Classificação com MLPClassifier (scikit-learn) pré-treinado
- Retorno de probabilidades por classe
- Acurácia de 99%+

#### 4. Interface Streamlit (`app.py`)
- Upload de arquivos (PDF, JPG, PNG)
- Pipeline completo integrado
- Visualização de resultados
- Detalhes do processamento
- Modo fallback com classificação simulada

### Arquitetura do Sistema

```
Upload → Extração de Texto → Pré-processamento → Tokenização BERT → MLP → Resultado
```

1. **Upload**: Usuário faz upload de PDF ou imagem
2. **Extração**: Docling extrai texto do documento
3. **Pré-processamento**: NLTK limpa e normaliza o texto
4. **Tokenização**: BERT converte texto em embeddings
5. **Classificação**: MLP classifica o documento
6. **Resultado**: Interface exibe a classificação com probabilidades

## 📝 Uso

### Passo a Passo

1. **Inicie a aplicação**:
   ```bash
   streamlit run app.py
   ```

2. **Acesse no navegador**: `http://localhost:8501`

3. **Faça upload de um documento**:
   - Clique em "Browse files"
   - Selecione um arquivo JPG, PNG ou PDF
   - Aguarde o preview aparecer

4. **Classifique o documento**:
   - Clique no botão "🚀 Classificar Documento"
   - Aguarde o processamento (pode levar alguns segundos)
   - Veja os resultados com probabilidades por tipo

5. **Explore os detalhes**:
   - Expanda "Ver detalhes do processamento" para ver o texto extraído
   - Visualize as probabilidades de cada tipo de documento

### Classes de Documentos

O sistema classifica documentos nas seguintes categorias:

- **Balancete**: Demonstrativos de contas contábeis
- **Boleto**: Boletos bancários de pagamento
- **Cupom Fiscal**: Cupons fiscais de compras
- **Nota Fiscal**: Notas fiscais eletrônicas ou físicas
- **Recibo**: Recibos de pagamento

## ⚠️ Notas Importantes

### Requisitos de Hardware
- **RAM**: Mínimo 4GB recomendado (8GB+ ideal)
- **Processamento**: O BERT pode demorar alguns segundos na primeira execução
- **Espaço em disco**: ~2GB para modelos BERT

### Limitações
- Arquivos muito grandes (>10MB) podem causar lentidão
- PDFs escaneados requerem OCR (incluído via docling)
- Primeira execução baixa modelos do HuggingFace (~500MB)

## 🤝 Contribuição

Contribuições são bem-vindas! Por favor, abra uma issue ou pull request para sugerir melhorias.

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo LICENSE para mais detalhes.


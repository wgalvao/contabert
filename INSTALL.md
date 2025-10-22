# 📦 Guia de Instalação - ContaBERT

## Visão Geral

Este documento fornece instruções detalhadas para instalar todas as dependências do ContaBERT.

## Requisitos do Sistema

- **Python**: 3.8 ou superior
- **RAM**: Mínimo 4GB (recomendado 8GB)
- **Espaço em disco**: ~3GB
  - ~500MB para dependências Python
  - ~1.5GB para modelos BERT (download automático)
  - ~1GB para workspace e cache

## Instalação Passo a Passo

### 1. Verificar Python

```bash
python --version
# ou
python3 --version
```

Se o Python não estiver instalado, baixe em: https://www.python.org/downloads/

### 2. Criar Ambiente Virtual (Recomendado)

**Linux/Mac**:
```bash
python3 -m venv venv
source venv/bin/activate
```

**Windows**:
```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Atualizar pip

```bash
pip install --upgrade pip
```

### 4. Instalar Dependências

#### Instalação Completa (Recomendada)

```bash
pip install -r requirements.txt
```

Esta instalação pode demorar 10-20 minutos dependendo da sua conexão.

#### Instalação por Etapas (Se houver problemas)

**Etapa 1 - Pacotes básicos**:
```bash
pip install streamlit pandas numpy Pillow joblib
```

**Etapa 2 - NLP**:
```bash
pip install nltk unidecode
```

**Etapa 3 - Machine Learning**:
```bash
pip install scikit-learn
```

**Etapa 4 - Deep Learning**:
```bash
pip install torch torchvision
pip install transformers
```

**Etapa 5 - OCR (Opcional mas recomendado)**:
```bash
pip install docling docling_core pymupdf
```

### 5. Baixar Dados do NLTK

Execute o Python interativamente:

```python
python
>>> import nltk
>>> nltk.download('punkt')
>>> nltk.download('stopwords')
>>> nltk.download('rslp')
>>> exit()
```

Ou simplesmente execute o teste, que fará o download automaticamente:
```bash
python test_pipeline.py
```

### 6. Verificar Instalação

```bash
python test_pipeline.py
```

Você deve ver algo como:
```
CONTABERT - TESTE DO SISTEMA
============================================================
Testando importações de módulos...
Streamlit                      ✅ OK
Pandas                         ✅ OK
...
Total: 6/6 testes passaram
```

## Problemas Comuns e Soluções

### Erro: "No module named 'torch'"

**Solução**:
```bash
pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu
```

### Erro: "No module named 'docling'"

**Solução**:
```bash
pip install docling docling_core
```

A aplicação funcionará sem docling, mas não conseguirá extrair texto de PDFs/imagens.

### Erro: "Microsoft Visual C++ 14.0 is required" (Windows)

**Solução**:
1. Baixe e instale: [Microsoft C++ Build Tools](https://visualstudio.microsoft.com/visual-cpp-build-tools/)
2. Ou instale versões pré-compiladas: `pip install --only-binary :all: <pacote>`

### Erro de memória durante instalação

**Solução**:
```bash
pip install --no-cache-dir -r requirements.txt
```

### Problemas com SSL/certificados

**Solução**:
```bash
pip install --trusted-host pypi.org --trusted-host files.pythonhosted.org -r requirements.txt
```

## Instalação em Ambientes Específicos

### Google Colab

```python
!pip install -r requirements.txt
```

### Conda

```bash
conda create -n contabert python=3.10
conda activate contabert
pip install -r requirements.txt
```

### Docker (Avançado)

```dockerfile
FROM python:3.10-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8501
CMD ["streamlit", "run", "app.py"]
```

Construir e executar:
```bash
docker build -t contabert .
docker run -p 8501:8501 contabert
```

## Versões Testadas

As seguintes versões foram testadas e funcionam corretamente:

- Python: 3.8, 3.9, 3.10, 3.11
- Streamlit: 1.28+
- PyTorch: 2.0+
- Transformers: 4.30+
- Scikit-learn: 1.3+

## Após a Instalação

1. **Teste o sistema**:
   ```bash
   python test_pipeline.py
   ```

2. **Execute a aplicação**:
   ```bash
   streamlit run app.py
   ```

3. **Acesse no navegador**:
   ```
   http://localhost:8501
   ```

## Desinstalação

Para remover o ambiente:

**Com venv**:
```bash
deactivate  # Sair do ambiente virtual
rm -rf venv  # Remover pasta do ambiente
```

**Com Conda**:
```bash
conda deactivate
conda env remove -n contabert
```

## Suporte

Se você encontrar problemas durante a instalação:

1. Execute `python test_pipeline.py` e anote os erros
2. Verifique a versão do Python: `python --version`
3. Verifique a versão do pip: `pip --version`
4. Tente instalar as dependências individualmente conforme a seção "Instalação por Etapas"

## Recursos Adicionais

- [Documentação do Streamlit](https://docs.streamlit.io)
- [Documentação do PyTorch](https://pytorch.org/docs)
- [Documentação do Transformers](https://huggingface.co/docs/transformers)
- [Documentação do NLTK](https://www.nltk.org)

---

**Última atualização**: Outubro 2024


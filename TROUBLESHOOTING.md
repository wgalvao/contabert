# 🔧 Solução de Problemas - ContaBERT

## Problemas Comuns e Soluções

### ❌ Erro: "Could not import module 'DistilBertModel'"

**Sintoma**:
```
Erro ao carregar modelos: Could not import module 'DistilBertModel'. 
Are this object's requirements defined correctly?
```

**Causa 1**: A biblioteca `transformers` não está instalada.

**Solução 1**:
```bash
pip install transformers torch
```

**Causa 2**: Erro `ModuleNotFoundError: No module named '_lzma'` (comum no macOS com ASDF)

**Sintoma adicional**:
```
ModuleNotFoundError: No module named '_lzma'
```

**Soluções para o problema _lzma**:

**Opção 1 - Instalar xz e recompilar Python (ASDF)**:
```bash
# Instalar xz via Homebrew
brew install xz

# Reinstalar Python com suporte a lzma
asdf uninstall python 3.11.6
asdf install python 3.11.6

# Recriar ambiente virtual
rm -rf .venv
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

**Opção 2 - Usar Python do sistema ou Homebrew**:
```bash
# Instalar Python via Homebrew
brew install python@3.11

# Usar esse Python
/opt/homebrew/bin/python3.11 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

**Opção 3 - Usar transformers sem torchvision (rápido)**:
```bash
# Desinstalar torchvision que causa o problema
pip uninstall torchvision -y

# Instalar apenas torch e transformers
pip install torch transformers
```

**Opção 4 - Testar se funciona mesmo com o aviso**:
```bash
# Às vezes o modelo funciona mesmo com o aviso
python test_pipeline.py
```

---

### ❌ Erro: "No module named 'transformers'"

**Sintoma**:
```
ImportError: No module named 'transformers'
```

**Solução**:
```bash
pip install transformers torch
```

---

### ❌ Erro: "No module named 'nltk'"

**Sintoma**:
```
ModuleNotFoundError: No module named 'nltk'
```

**Solução**:
```bash
pip install nltk
python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords'); nltk.download('rslp')"
```

---

### ❌ Erro: "No module named 'docling'"

**Sintoma**:
```
ImportError: No module named 'docling'
```

**Solução**:
```bash
pip install docling docling_core pymupdf
```

**Nota**: A aplicação funcionará sem docling, mas não poderá extrair texto de PDFs/imagens.

---

### ❌ Erro: "No module named 'streamlit'"

**Sintoma**:
```
ModuleNotFoundError: No module named 'streamlit'
```

**Solução**:
```bash
pip install streamlit
```

---

### ❌ Erro: Versões incompatíveis do scikit-learn

**Sintoma**:
```
InconsistentVersionWarning: Trying to unpickle estimator MLPClassifier 
from version 1.6.1 when using version 1.7.2
```

**Causa**: O modelo foi treinado com uma versão diferente do scikit-learn.

**Soluções**:

**Opção 1** - Atualizar scikit-learn (recomendado):
```bash
pip install --upgrade scikit-learn
```

**Opção 2** - Usar versão específica:
```bash
pip install scikit-learn==1.6.1
```

**Opção 3** - Re-treinar o modelo:
- Abra `04_Train_BERT_FINAL.ipynb`
- Execute todas as células
- O novo modelo será compatível

**Nota**: Esse aviso geralmente não impede o funcionamento.

---

### ❌ Erro: Modelo não encontrado

**Sintoma**:
```
FileNotFoundError: Modelo não encontrado em mlp_classifier_model.joblib
```

**Solução**:

1. **Verificar se o arquivo existe**:
   ```bash
   ls -lh mlp_classifier_model.joblib
   ```

2. **Se não existir, treinar o modelo**:
   - Abra o notebook `04_Train_BERT_FINAL.ipynb`
   - Execute todas as células
   - O modelo será salvo automaticamente

3. **Ou copiar de backup** (se disponível):
   ```bash
   cp /caminho/do/backup/mlp_classifier_model.joblib .
   ```

---

### ❌ Erro de memória (Out of Memory)

**Sintoma**:
```
RuntimeError: CUDA out of memory
# ou
MemoryError
```

**Soluções**:

1. **Usar CPU em vez de GPU** (já configurado por padrão):
   ```python
   # O código já usa CPU automaticamente
   device = torch.device('cpu')
   ```

2. **Fechar outros programas**:
   - Libere RAM fechando aplicativos
   - Mínimo 4GB RAM recomendado

3. **Processar arquivos menores**:
   - Limite de 10MB por arquivo

---

### ❌ Erro ao extrair texto de PDF

**Sintoma**:
```
Erro ao extrair texto do PDF: ...
```

**Soluções**:

1. **Verificar se docling está instalado**:
   ```bash
   pip install docling docling_core pymupdf
   ```

2. **Verificar se o PDF não está corrompido**:
   - Tente abrir o PDF em outro programa
   - Tente converter para outro formato

3. **Verificar tamanho do arquivo**:
   - Máximo 10MB
   - PDFs muito grandes podem falhar

---

### ❌ Erro: "Port 8501 already in use"

**Sintoma**:
```
OSError: [Errno 48] Address already in use
```

**Soluções**:

**Opção 1** - Matar processo na porta:
```bash
# Mac/Linux
lsof -ti:8501 | xargs kill -9

# Windows
netstat -ano | findstr :8501
taskkill /PID <PID> /F
```

**Opção 2** - Usar outra porta:
```bash
streamlit run app.py --server.port 8502
```

---

### ❌ Testes falhando

**Sintoma**:
```
Total: 1/6 testes passaram
```

**Solução**:

1. **Executar testes para diagnosticar**:
   ```bash
   python test_pipeline.py
   ```

2. **Instalar dependências faltantes**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Verificar Python**:
   ```bash
   python --version  # Deve ser 3.8+
   ```

---

### ⚠️ Aviso: Downloads na primeira execução

**Sintoma**:
```
Downloading: "distilbert-base-uncased"
```

**Causa**: Normal! Na primeira execução, o BERT baixa ~500MB de modelos.

**Solução**: Aguarde o download completar (pode levar 5-10 minutos).

---

## 🔍 Diagnóstico Geral

### Passo 1: Verificar Python
```bash
python --version
# Deve ser 3.8 ou superior
```

### Passo 2: Verificar pip
```bash
pip --version
pip install --upgrade pip
```

### Passo 3: Testar importações
```bash
python test_pipeline.py
```

### Passo 4: Verificar dependências
```bash
pip list | grep -E "streamlit|torch|transformers|nltk|sklearn"
```

### Passo 5: Reinstalar tudo
```bash
pip uninstall -y streamlit torch transformers nltk scikit-learn
pip install -r requirements.txt
```

---

## 📞 Ainda com problemas?

### Coletar informações para debug:

```bash
# Versões
python --version
pip --version
pip list

# Teste completo
python test_pipeline.py > debug.log 2>&1

# Verificar modelo
python -c "import joblib; m=joblib.load('mlp_classifier_model.joblib'); print(type(m))"
```

### Compartilhe:
- Saída do `test_pipeline.py`
- Versão do Python
- Sistema operacional
- Mensagem de erro completa

---

## ✅ Instalação Limpa (Recomendado)

Se nada funcionar, tente uma instalação limpa:

```bash
# 1. Criar novo ambiente virtual
python -m venv venv_clean
source venv_clean/bin/activate  # Windows: venv_clean\Scripts\activate

# 2. Atualizar pip
pip install --upgrade pip

# 3. Instalar dependências
pip install -r requirements.txt

# 4. Testar
python test_pipeline.py

# 5. Executar
streamlit run app.py
```

---

## 🎯 Checklist de Verificação

Antes de pedir ajuda, verifique:

- [ ] Python 3.8+ instalado
- [ ] pip atualizado
- [ ] Executou `pip install -r requirements.txt`
- [ ] Executou `python test_pipeline.py`
- [ ] Arquivo `mlp_classifier_model.joblib` existe
- [ ] Tem 4GB+ RAM disponível
- [ ] Tem 3GB+ espaço em disco

---

**Desenvolvido para**: PIBIC - UNITINS  
**Última atualização**: Outubro 2024


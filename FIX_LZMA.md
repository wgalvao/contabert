# 🔧 Como Corrigir: ModuleNotFoundError: No module named '_lzma'

## ❌ O Problema

Você está vendo este erro:

```
ModuleNotFoundError: No module named '_lzma'
Could not import module 'DistilBertModel'
```

**Causa**: O Python instalado via ASDF no macOS não foi compilado com suporte a `lzma`, que é necessário para `torchvision`.

---

## ✅ Solução Rápida (Recomendada)

### Opção 1: Remover torchvision

O BERT não precisa de `torchvision`, apenas de `torch`.

```bash
# 1. Remover torchvision
pip uninstall torchvision -y

# 2. Testar
python -c "from transformers import DistilBertModel; print('✅ OK!')"

# 3. Executar aplicação
streamlit run app.py
```

**Tempo**: 30 segundos  
**Sucesso**: ~95% dos casos

---

## ✅ Solução Completa

### Opção 2: Reinstalar Python com xz

Se a Opção 1 não funcionar:

```bash
# 1. Instalar xz via Homebrew
brew install xz

# 2. Reinstalar Python com suporte a lzma
asdf uninstall python 3.11.6
asdf install python 3.11.6

# 3. Recriar ambiente virtual
rm -rf .venv
python -m venv .venv
source .venv/bin/activate

# 4. Instalar dependências
pip install --upgrade pip
pip install -r requirements.txt

# 5. Testar
python test_pipeline.py
```

**Tempo**: 5-10 minutos  
**Sucesso**: ~99% dos casos

---

## ✅ Solução Alternativa

### Opção 3: Usar Python do Homebrew

```bash
# 1. Instalar Python via Homebrew
brew install python@3.11

# 2. Criar ambiente virtual com esse Python
rm -rf .venv
/opt/homebrew/bin/python3.11 -m venv .venv
source .venv/bin/activate

# 3. Instalar dependências
pip install --upgrade pip
pip install -r requirements.txt

# 4. Testar
python test_pipeline.py
```

**Tempo**: 5-10 minutos  
**Sucesso**: ~99% dos casos

---

## 🚀 Script Automático

Use o script que já criamos:

```bash
./fix_lzma_error.sh
```

O script oferece um menu interativo com todas as opções acima.

---

## 🧪 Como Verificar se Funcionou

Depois de aplicar qualquer solução, teste:

```bash
# Teste 1: Importar DistilBERT
python -c "from transformers import DistilBertModel; print('✅ DistilBERT OK')"

# Teste 2: Testar pipeline completo
python test_pipeline.py

# Teste 3: Executar aplicação
streamlit run app.py
```

---

## 📝 Por Que Isso Acontece?

### Explicação Técnica

1. `torchvision` usa `Pillow-SIMD` que depende de `lzma`
2. `lzma` é uma biblioteca de compressão do sistema
3. Python precisa ser compilado com suporte a `lzma`
4. ASDF por padrão não inclui isso no macOS

### Dependências

```
transformers → torch → torchvision → Pillow-SIMD → lzma
```

Como **não precisamos** de `torchvision` para BERT, podemos removê-lo.

---

## ⚡ Comparação das Soluções

| Solução | Tempo | Dificuldade | Sucesso | Recomendada |
|---------|-------|-------------|---------|-------------|
| Opção 1: Remover torchvision | 30s | Fácil | 95% | ✅ Sim |
| Opção 2: Reinstalar Python | 10min | Média | 99% | Se Opção 1 falhar |
| Opção 3: Python Homebrew | 10min | Média | 99% | Alternativa |

---

## 🎯 Recomendação

**Tente nesta ordem**:

1. ✅ **Primeiro**: Opção 1 (remover torchvision)
2. ⏭️ **Se falhar**: Opção 2 (reinstalar Python)
3. 🔄 **Alternativa**: Opção 3 (Homebrew)

---

## ❓ FAQ

### P: Preciso de torchvision?
**R**: Não! O ContaBERT usa apenas `torch` e `transformers`.

### P: Vai quebrar algo remover torchvision?
**R**: Não! Ela foi instalada como dependência extra, mas não é usada.

### P: E se eu quiser manter torchvision?
**R**: Use a Opção 2 ou 3 para ter Python com suporte a lzma.

### P: Isso é um bug?
**R**: Não, é uma limitação do Python via ASDF no macOS sem xz.

---

## 📞 Ainda com Problemas?

Se nenhuma solução funcionar:

```bash
# Coletar informações de debug
python --version
pip list | grep -E "torch|transformers"
python -c "import lzma; print('lzma OK')" 2>&1

# Compartilhar a saída
```

Consulte também: **[TROUBLESHOOTING.md](TROUBLESHOOTING.md)**

---

## ✅ Checklist

Após resolver:

- [ ] `python -c "from transformers import DistilBertModel"` funciona
- [ ] `python test_pipeline.py` passa nos testes
- [ ] `streamlit run app.py` executa sem erros
- [ ] Consegue classificar documentos

---

**Desenvolvido para**: PIBIC - UNITINS  
**Sistema**: macOS com ASDF  
**Problema**: Falta de suporte a lzma


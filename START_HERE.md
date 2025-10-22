# 🚀 BEM-VINDO AO CONTABERT!

## 👋 Olá!

Você acabou de receber um **sistema completo de classificação de documentos contábeis** usando Inteligência Artificial.

---

## ⚡ Início Rápido (3 passos)

### 1️⃣ Instalar Dependências

```bash
pip install -r requirements.txt
```

⏱️ **Tempo**: 5-10 minutos (download de ~500MB)

### 2️⃣ Testar Sistema

```bash
python test_pipeline.py
```

✅ Verifica se tudo está funcionando

### 3️⃣ Executar Aplicação

```bash
streamlit run app.py
```

🌐 Abre automaticamente em: `http://localhost:8501`

---

## 📚 Documentação Disponível

Temos **5 documentos** para você:

### 🏃 Para Começar Rápido
👉 **[QUICKSTART.md](QUICKSTART.md)** - Guia de 5 minutos

### 🔧 Para Instalação Detalhada
👉 **[INSTALL.md](INSTALL.md)** - Instalação completa + solução de problemas

### 📖 Para Entender o Sistema
👉 **[README.md](README.md)** - Documentação principal

### 🏗️ Para Desenvolvedores
👉 **[ARCHITECTURE.md](ARCHITECTURE.md)** - Arquitetura técnica

### 📊 Para Visão Geral
👉 **[SUMMARY.md](SUMMARY.md)** - Resumo executivo

---

## 🎯 O Que Este Sistema Faz?

### Entrada
- 📄 PDFs
- 🖼️ Imagens (JPG, PNG)

### Processamento
- 🔍 Extração de texto (OCR com Docling)
- 🧹 Limpeza e normalização (NLTK)
- 🤖 Análise com BERT (DistilBERT)
- 🎯 Classificação com MLPClassifier (scikit-learn)

### Saída
- 📊 Tipo do documento
- 🎯 Confiança da classificação
- 📈 Probabilidades detalhadas

---

## 🏷️ Tipos de Documentos Classificados

1. **Balancete** - Demonstrativos contábeis
2. **Boleto** - Boletos de pagamento
3. **Cupom Fiscal** - Cupons de compra
4. **Nota Fiscal** - Notas fiscais
5. **Recibo** - Recibos de pagamento

---

## 🎓 Nível de Conhecimento Necessário

### Para Usar a Aplicação
- ❌ Não precisa saber programar
- ❌ Não precisa entender de IA
- ✅ Apenas abrir no navegador e usar

### Para Instalar
- ✅ Saber usar terminal/prompt
- ✅ Ter Python instalado
- ✅ Executar comandos simples

### Para Desenvolver
- ✅ Python intermediário/avançado
- ✅ Machine Learning básico
- ✅ Streamlit básico

---

## 🆘 Precisa de Ajuda?

### 1. ⚠️ Erro "_lzma" no macOS?
**Solução rápida**: `pip uninstall torchvision -y`  
Leia: **[FIX_LZMA.md](FIX_LZMA.md)** ou execute `./fix_lzma_error.sh`

### 2. Problemas na Instalação?
Leia: **[INSTALL.md](INSTALL.md)**

### 3. Algo não funciona?
Execute: `python test_pipeline.py`

### 4. Outros erros?
Leia: **[TROUBLESHOOTING.md](TROUBLESHOOTING.md)**

### 4. Quer entender melhor?
Leia: **[ARCHITECTURE.md](ARCHITECTURE.md)**

### 5. Precisa de exemplos?
Veja os notebooks na pasta do projeto

---

## ✅ Checklist Rápido

Antes de começar, verifique:

- [ ] Python 3.8+ instalado
- [ ] pip atualizado: `pip install --upgrade pip`
- [ ] Arquivo `mlp_classifier_model.joblib` presente
- [ ] Pelo menos 4GB de RAM disponível
- [ ] 3GB de espaço em disco livre

---

## 🎬 Exemplo de Uso

### Passo a Passo Completo:

1. **Abra o terminal** na pasta do projeto

2. **Execute**:
   ```bash
   streamlit run app.py
   ```

3. **No navegador**:
   - Veja a interface abrir automaticamente
   - Clique em "Browse files"
   - Selecione um PDF ou imagem
   - Clique em "🚀 Classificar Documento"
   - Veja o resultado!

4. **Resultado esperado**:
   ```
   Tipo Identificado: Recibo
   Confiança: 95%
   
   Probabilidades:
   - Recibo: 95%
   - Boleto: 3%
   - Nota Fiscal: 1%
   - Cupom Fiscal: 0.5%
   - Balancete: 0.5%
   ```

---

## 🔧 Scripts Úteis

### Linux/Mac
```bash
chmod +x run.sh    # Tornar executável
./run.sh           # Executar
```

### Windows
```bash
run.bat            # Executar
```

### Python Direto
```bash
python test_pipeline.py     # Testar
streamlit run app.py        # Executar
```

---

## 📊 Performance Esperada

| Item                    | Valor          |
|-------------------------|----------------|
| Primeira execução       | 30-60s         |
| Execuções seguintes     | 5-10s          |
| Acurácia do modelo      | ~99%           |
| Tamanho máximo arquivo  | 10MB           |
| RAM necessária          | 4GB+           |

---

## 🎨 Estrutura do Projeto

```
📦 contabert/
│
├── 🚀 EXECUTAR PRIMEIRO
│   ├── START_HERE.md          ← VOCÊ ESTÁ AQUI
│   └── QUICKSTART.md          ← Próximo passo
│
├── 🔧 SCRIPTS
│   ├── app.py                 ← Aplicação principal
│   ├── run.sh                 ← Executar (Mac/Linux)
│   └── run.bat                ← Executar (Windows)
│
├── 📚 DOCUMENTAÇÃO
│   ├── README.md              ← Docs principais
│   ├── INSTALL.md             ← Instalação
│   ├── ARCHITECTURE.md        ← Arquitetura
│   └── SUMMARY.md             ← Resumo
│
├── 🧪 TESTES
│   └── test_pipeline.py       ← Testar sistema
│
├── 🤖 MÓDULOS
│   ├── text_extractor.py      ← OCR
│   ├── text_preprocessor.py   ← Limpeza
│   └── classifier.py          ← IA
│
└── 📊 MODELO
    └── mlp_classifier_model.joblib
```

---

## 🎯 Objetivos do Projeto

✅ **Facilitar** a classificação de documentos contábeis  
✅ **Automatizar** processos manuais  
✅ **Aumentar** a precisão da classificação  
✅ **Reduzir** tempo de processamento  
✅ **Democratizar** o uso de IA  

---

## 🔥 Diferenciais

### 1. Completo
- Tudo incluído, nada a mais para instalar (além das dependências)

### 2. Fácil
- Interface intuitiva
- Sem configuração complexa

### 3. Preciso
- 99% de acurácia
- Modelo BERT state-of-the-art

### 4. Documentado
- 5 documentos completos
- Código comentado
- Exemplos práticos

### 5. Testado
- Suite de testes incluída
- Validação automática

---

## 🌟 Vamos Começar?

### Opção 1: Usuário Final (Apenas usar)
```bash
pip install -r requirements.txt
streamlit run app.py
```
✅ Pronto! Use no navegador.

### Opção 2: Desenvolvedor (Entender + usar)
1. Leia: **ARCHITECTURE.md**
2. Execute: `python test_pipeline.py`
3. Explore: Os notebooks (.ipynb)
4. Execute: `streamlit run app.py`

### Opção 3: Pesquisador (Estudar)
1. Leia: **README.md**
2. Leia: **SUMMARY.md**
3. Veja: Notebooks de treinamento
4. Experimente: Modificar parâmetros

---

## 💡 Dicas Importantes

### ✅ Faça:
- Execute os testes antes de usar
- Leia o QUICKSTART.md
- Use arquivos de boa qualidade
- Aguarde o primeiro carregamento dos modelos

### ❌ Evite:
- Arquivos muito grandes (>10MB)
- Imagens de baixa qualidade
- Usar sem testar primeiro
- Modificar código sem backup

---

## 🎓 Próximos Passos Sugeridos

1. **Agora**: Leia [QUICKSTART.md](QUICKSTART.md)
2. **Depois**: Execute `python test_pipeline.py`
3. **Então**: Execute `streamlit run app.py`
4. **Finalmente**: Teste com seus documentos!

---

## 🏆 Você Está Pronto!

**Tudo que você precisa está aqui**:
- ✅ Código completo
- ✅ Modelo treinado
- ✅ Documentação detalhada
- ✅ Scripts de teste
- ✅ Exemplos práticos

**Basta começar! 🚀**

---

## 📞 Suporte

Se algo não funcionar:
1. Execute: `python test_pipeline.py`
2. Leia a saída dos erros
3. Consulte: [INSTALL.md](INSTALL.md)
4. Verifique: Versão do Python (`python --version`)

---

**Desenvolvido para PIBIC - UNITINS**  
**Versão**: 1.0.0  
**Data**: Outubro 2024  

---

# 🎉 Bom Trabalho!

**Pronto para classificar milhares de documentos com IA!**

👉 **Próximo Passo**: [QUICKSTART.md](QUICKSTART.md)


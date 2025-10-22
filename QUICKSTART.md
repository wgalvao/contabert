# 🚀 Guia de Início Rápido - ContaBERT

## Pré-requisitos

- Python 3.8 ou superior
- pip (gerenciador de pacotes Python)
- 4GB RAM (recomendado 8GB+)
- 2GB de espaço em disco

## Instalação Rápida

### 1. Instalar Dependências

```bash
pip install -r requirements.txt
```

**Nota**: A instalação pode demorar alguns minutos, pois inclui PyTorch e outros pacotes grandes.

### 2. Verificar Instalação

```bash
python test_pipeline.py
```

Este script irá:
- Verificar se todas as dependências foram instaladas
- Baixar dados necessários do NLTK
- Testar os módulos personalizados
- Verificar se o modelo MLP existe
- Executar um teste completo do pipeline

### 3. Executar a Aplicação

**Linux/Mac**:
```bash
./run.sh
```

**Windows**:
```bash
run.bat
```

**Ou diretamente**:
```bash
streamlit run app.py
```

### 4. Acessar no Navegador

A aplicação abrirá automaticamente em: `http://localhost:8501`

## Solução de Problemas

### Erro: "No module named 'X'"

Reinstale as dependências:
```bash
pip install -r requirements.txt --upgrade
```

### Erro: "Modelo não encontrado"

Certifique-se de que o arquivo `mlp_classifier_model.joblib` está na raiz do projeto. Se não estiver:
1. Execute o notebook `04_Train_BERT_FINAL.ipynb` para treinar o modelo
2. Ou copie o modelo já treinado para a pasta do projeto

A aplicação funcionará em modo simulado mesmo sem o modelo.

### Erro de memória ao carregar BERT

Se você tiver pouca RAM:
1. Feche outros aplicativos
2. Use a versão CPU do PyTorch (já incluída no requirements.txt)
3. Aguarde alguns segundos na primeira execução (download de modelos)

### Erro ao extrair texto de PDF/imagem

Verifique se o docling está instalado:
```bash
pip install docling docling_core pymupdf
```

## Estrutura de Pastas

```
contabert/
├── app.py                      # ← Arquivo principal
├── mlp_classifier_model.joblib # ← Modelo treinado (necessário)
├── requirements.txt            # ← Dependências
└── run.sh / run.bat           # ← Scripts de inicialização
```

## Uso Básico

1. **Upload**: Clique em "Browse files" e selecione um PDF ou imagem
2. **Preview**: Visualize o documento carregado
3. **Classificar**: Clique em "🚀 Classificar Documento"
4. **Resultado**: Veja o tipo identificado e as probabilidades

## Performance

- **Primeira execução**: ~30-60 segundos (download de modelos BERT)
- **Execuções seguintes**: ~5-10 segundos por documento
- **Tamanho máximo**: 10MB por arquivo

## Tipos de Documentos Suportados

- ✅ Balancete
- ✅ Boleto
- ✅ Cupom Fiscal
- ✅ Nota Fiscal
- ✅ Recibo

## Próximos Passos

Após a instalação, consulte o `README.md` para informações detalhadas sobre:
- Arquitetura do sistema
- Detalhes técnicos
- Contribuições
- Licença

## Contato e Suporte

Para problemas ou dúvidas:
1. Execute `python test_pipeline.py` e compartilhe o resultado
2. Verifique os logs de erro
3. Consulte a documentação completa no `README.md`

---

**Desenvolvido como parte do projeto PIBIC - UNITINS**


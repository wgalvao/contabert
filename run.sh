#!/bin/bash
# Script de inicialização do ContaBERT

echo "======================================"
echo "ContaBERT - Classificador de Documentos"
echo "======================================"
echo ""

# Verificar se o Python está instalado
if ! command -v python3 &> /dev/null; then
    echo "❌ Python3 não encontrado. Por favor, instale o Python 3.8 ou superior."
    exit 1
fi

echo "✅ Python encontrado: $(python3 --version)"
echo ""

# Verificar se as dependências estão instaladas
echo "Verificando dependências..."
python3 -c "import streamlit" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "⚠️  Dependências não encontradas."
    echo "Instalando dependências..."
    pip3 install -r requirements.txt
    if [ $? -ne 0 ]; then
        echo "❌ Erro ao instalar dependências."
        exit 1
    fi
fi

echo "✅ Dependências instaladas"
echo ""

# Verificar se o modelo existe
if [ ! -f "mlp_classifier_model.joblib" ]; then
    echo "⚠️  Modelo MLP não encontrado (mlp_classifier_model.joblib)"
    echo "   A aplicação funcionará em modo simulado."
    echo ""
fi

# Executar testes (opcional)
read -p "Deseja executar os testes do sistema? (s/N): " -n 1 -r
echo
if [[ $REPLY =~ ^[Ss]$ ]]; then
    python3 test_pipeline.py
    echo ""
    read -p "Pressione Enter para continuar..."
fi

# Iniciar aplicação
echo ""
echo "Iniciando ContaBERT..."
echo "A aplicação será aberta no navegador em http://localhost:8501"
echo ""
echo "Pressione Ctrl+C para encerrar a aplicação."
echo ""

streamlit run app.py


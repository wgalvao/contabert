#!/bin/bash
# Script para corrigir erro de _lzma no macOS com ASDF

echo "======================================"
echo "Fix LZMA Error - ContaBERT"
echo "======================================"
echo ""

echo "Esse script corrige o erro:"
echo "  ModuleNotFoundError: No module named '_lzma'"
echo ""

# Verificar se está no macOS
if [[ "$OSTYPE" != "darwin"* ]]; then
    echo "❌ Este script é apenas para macOS"
    exit 1
fi

echo "Escolha uma solução:"
echo ""
echo "1) Rápida - Desinstalar torchvision (recomendado)"
echo "2) Completa - Reinstalar Python com xz (requer Homebrew e ASDF)"
echo "3) Alternativa - Usar Python do Homebrew"
echo "4) Cancelar"
echo ""

read -p "Opção [1-4]: " option

case $option in
    1)
        echo ""
        echo "Opção 1: Desinstalando torchvision..."
        echo "======================================"
        pip uninstall torchvision -y
        echo ""
        echo "✅ Torchvision removido"
        echo ""
        echo "Testando importação..."
        python -c "from transformers import DistilBertModel; print('✅ Importação OK!')" 2>&1
        if [ $? -eq 0 ]; then
            echo ""
            echo "🎉 Problema resolvido!"
            echo ""
            echo "Próximo passo:"
            echo "  streamlit run app.py"
        else
            echo ""
            echo "⚠️  Ainda há problemas. Tente a Opção 2 ou 3."
        fi
        ;;
    
    2)
        echo ""
        echo "Opção 2: Reinstalando Python com suporte a lzma..."
        echo "======================================"
        
        # Verificar Homebrew
        if ! command -v brew &> /dev/null; then
            echo "❌ Homebrew não encontrado"
            echo "   Instale em: https://brew.sh"
            exit 1
        fi
        
        # Verificar ASDF
        if ! command -v asdf &> /dev/null; then
            echo "❌ ASDF não encontrado"
            exit 1
        fi
        
        # Instalar xz
        echo "Instalando xz..."
        brew install xz
        
        # Verificar versão do Python
        PYTHON_VERSION=$(python --version 2>&1 | awk '{print $2}')
        echo ""
        echo "Versão atual do Python: $PYTHON_VERSION"
        
        read -p "Reinstalar Python $PYTHON_VERSION? (s/N): " confirm
        if [[ $confirm =~ ^[Ss]$ ]]; then
            echo "Desinstalando Python $PYTHON_VERSION..."
            asdf uninstall python $PYTHON_VERSION
            
            echo "Instalando Python $PYTHON_VERSION com suporte a lzma..."
            asdf install python $PYTHON_VERSION
            
            echo ""
            echo "Removendo ambiente virtual antigo..."
            if [ -d ".venv" ]; then
                rm -rf .venv
            fi
            
            echo "Criando novo ambiente virtual..."
            python -m venv .venv
            source .venv/bin/activate
            
            echo "Instalando dependências..."
            pip install --upgrade pip
            pip install -r requirements.txt
            
            echo ""
            echo "✅ Reinstalação completa!"
            echo ""
            echo "Próximo passo:"
            echo "  source .venv/bin/activate"
            echo "  streamlit run app.py"
        else
            echo "Operação cancelada"
        fi
        ;;
    
    3)
        echo ""
        echo "Opção 3: Usando Python do Homebrew..."
        echo "======================================"
        
        # Verificar Homebrew
        if ! command -v brew &> /dev/null; then
            echo "❌ Homebrew não encontrado"
            echo "   Instale em: https://brew.sh"
            exit 1
        fi
        
        # Instalar Python via Homebrew
        echo "Instalando Python via Homebrew..."
        brew install python@3.11
        
        # Criar novo ambiente virtual
        echo ""
        echo "Removendo ambiente virtual antigo..."
        if [ -d ".venv" ]; then
            rm -rf .venv
        fi
        
        echo "Criando novo ambiente virtual com Python do Homebrew..."
        /opt/homebrew/bin/python3.11 -m venv .venv
        source .venv/bin/activate
        
        echo "Instalando dependências..."
        pip install --upgrade pip
        pip install -r requirements.txt
        
        echo ""
        echo "✅ Configuração completa!"
        echo ""
        echo "Próximo passo:"
        echo "  source .venv/bin/activate"
        echo "  streamlit run app.py"
        ;;
    
    4)
        echo "Operação cancelada"
        exit 0
        ;;
    
    *)
        echo "Opção inválida"
        exit 1
        ;;
esac

echo ""
echo "======================================"
echo "Para mais informações, consulte:"
echo "  TROUBLESHOOTING.md"
echo "======================================"


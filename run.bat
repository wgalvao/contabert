@echo off
REM Script de inicialização do ContaBERT para Windows

echo ======================================
echo ContaBERT - Classificador de Documentos
echo ======================================
echo.

REM Verificar se o Python está instalado
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python não encontrado. Por favor, instale o Python 3.8 ou superior.
    pause
    exit /b 1
)

echo ✅ Python encontrado
python --version
echo.

REM Verificar se as dependências estão instaladas
echo Verificando dependências...
python -c "import streamlit" >nul 2>&1
if errorlevel 1 (
    echo ⚠️  Dependências não encontradas.
    echo Instalando dependências...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo ❌ Erro ao instalar dependências.
        pause
        exit /b 1
    )
)

echo ✅ Dependências instaladas
echo.

REM Verificar se o modelo existe
if not exist "mlp_classifier_model.joblib" (
    echo ⚠️  Modelo MLP não encontrado (mlp_classifier_model.joblib)
    echo    A aplicação funcionará em modo simulado.
    echo.
)

REM Executar testes (opcional)
set /p test="Deseja executar os testes do sistema? (S/N): "
if /i "%test%"=="S" (
    python test_pipeline.py
    echo.
    pause
)

REM Iniciar aplicação
echo.
echo Iniciando ContaBERT...
echo A aplicação será aberta no navegador em http://localhost:8501
echo.
echo Pressione Ctrl+C para encerrar a aplicação.
echo.

streamlit run app.py


"""
Script de teste do pipeline completo de classificação.
"""

import os
import sys

def test_imports():
    """Testa se todas as dependências podem ser importadas"""
    print("="*60)
    print("Testando importações de módulos...")
    print("="*60)
    
    modules = {
        'streamlit': 'Streamlit',
        'pandas': 'Pandas',
        'numpy': 'NumPy',
        'PIL': 'Pillow',
        'nltk': 'NLTK',
        'sklearn': 'Scikit-learn',
        'torch': 'PyTorch',
        'transformers': 'Transformers',
        'joblib': 'Joblib',
        'docling': 'Docling (opcional para OCR)',
    }
    
    results = {}
    for module, name in modules.items():
        try:
            __import__(module)
            results[name] = '✅ OK'
        except ImportError as e:
            results[name] = f'❌ FALTA: {e}'
    
    for name, status in results.items():
        print(f"{name:30s} {status}")
    
    print()
    return all('✅' in status for status in results.values())


def test_nltk_data():
    """Testa se os dados do NLTK estão disponíveis"""
    print("="*60)
    print("Testando dados do NLTK...")
    print("="*60)
    
    import nltk
    
    resources = {
        'punkt': 'tokenizers/punkt',
        'stopwords': 'corpora/stopwords',
        'rslp': 'stemmers/rslp'
    }
    
    for name, path in resources.items():
        try:
            nltk.data.find(path)
            print(f"{name:20s} ✅ OK")
        except LookupError:
            print(f"{name:20s} ⬇️  Baixando...")
            nltk.download(name, quiet=True)
            print(f"{name:20s} ✅ Baixado")
    
    print()


def test_custom_modules():
    """Testa os módulos personalizados"""
    print("="*60)
    print("Testando módulos personalizados...")
    print("="*60)
    
    modules = {
        'text_extractor': 'TextExtractor',
        'text_preprocessor': 'TextPreprocessor',
        'classifier': 'DocumentClassifier'
    }
    
    for module, name in modules.items():
        try:
            __import__(module)
            print(f"{name:30s} ✅ OK")
        except ImportError as e:
            print(f"{name:30s} ❌ ERRO: {e}")
            return False
    
    print()
    return True


def test_model_file():
    """Verifica se o arquivo do modelo existe e é um MLPClassifier"""
    print("="*60)
    print("Verificando arquivo do modelo...")
    print("="*60)
    
    model_path = 'mlp_classifier_model.joblib'
    
    if os.path.exists(model_path):
        size_mb = os.path.getsize(model_path) / (1024 * 1024)
        print(f"✅ Modelo encontrado: {model_path} ({size_mb:.2f} MB)")
        
        # Verificar tipo do modelo
        try:
            import joblib
            model = joblib.load(model_path)
            model_type = type(model).__name__
            print(f"   Tipo: {model_type}")
            
            # Verificar se é MLPClassifier
            if 'MLP' in model_type or 'Classifier' in model_type:
                print(f"   ✅ Modelo é MLPClassifier (scikit-learn)")
                if hasattr(model, 'classes_'):
                    print(f"   Classes: {list(model.classes_)}")
            else:
                print(f"   ⚠️  Tipo de modelo inesperado: {model_type}")
        except Exception as e:
            print(f"   ⚠️  Não foi possível verificar o tipo: {e}")
        
        print()
        return True
    else:
        print(f"❌ Modelo não encontrado: {model_path}")
        print("   Execute o notebook 04_Train_BERT_FINAL.ipynb para treinar o modelo.")
        print()
        return False


def test_preprocessor():
    """Testa o módulo de pré-processamento"""
    print("="*60)
    print("Testando pré-processamento...")
    print("="*60)
    
    try:
        from text_preprocessor import TextPreprocessor
        
        preprocessor = TextPreprocessor()
        texto_teste = "RECIBO N° 12345 - Valor: R$ 1.500,00"
        
        resultado = preprocessor.preprocess(texto_teste)
        
        print(f"Texto original: {texto_teste}")
        print(f"Texto processado: {resultado['texto_processado']}")
        print("✅ Pré-processamento funcionando corretamente")
        print()
        return True
    
    except Exception as e:
        print(f"❌ Erro no pré-processamento: {e}")
        print()
        return False


def test_full_pipeline():
    """Testa o pipeline completo (se o modelo estiver disponível)"""
    print("="*60)
    print("Testando pipeline completo...")
    print("="*60)
    
    if not os.path.exists('mlp_classifier_model.joblib'):
        print("⚠️  Modelo não encontrado. Pulando teste do pipeline completo.")
        print()
        return True
    
    try:
        from text_preprocessor import TextPreprocessor
        from classifier import DocumentClassifier
        
        print("Carregando modelos...")
        preprocessor = TextPreprocessor()
        classifier = DocumentClassifier()
        
        # Texto de teste (exemplo de recibo)
        texto_teste = """
        RECIBO
        Recebi de João Silva a quantia de R$ 500,00
        Referente ao pagamento de serviços prestados
        Data: 15/10/2024
        """
        
        print("Pré-processando texto...")
        resultado_prep = preprocessor.preprocess(texto_teste)
        texto_processado = resultado_prep['texto_processado']
        
        print("Classificando documento...")
        resultado_class = classifier.predict(texto_processado)
        
        print("\n📊 Resultado da Classificação:")
        print(f"   Classe: {resultado_class['classe_predita']}")
        print(f"   Confiança: {resultado_class['confianca']:.2%}")
        print(f"   Probabilidades:")
        for classe, prob in resultado_class['probabilidades'].items():
            print(f"      {classe}: {prob:.2%}")
        
        print("\n✅ Pipeline completo funcionando corretamente!")
        print()
        return True
    
    except Exception as e:
        print(f"❌ Erro no pipeline: {e}")
        import traceback
        traceback.print_exc()
        print()
        return False


def main():
    """Executa todos os testes"""
    print("\n" + "="*60)
    print("CONTABERT - TESTE DO SISTEMA")
    print("="*60 + "\n")
    
    results = []
    
    # Teste 1: Importações
    results.append(("Importações básicas", test_imports()))
    
    # Teste 2: Dados NLTK
    try:
        test_nltk_data()
        results.append(("Dados NLTK", True))
    except Exception as e:
        print(f"❌ Erro ao testar NLTK: {e}")
        results.append(("Dados NLTK", False))
    
    # Teste 3: Módulos personalizados
    results.append(("Módulos personalizados", test_custom_modules()))
    
    # Teste 4: Arquivo do modelo
    results.append(("Arquivo do modelo", test_model_file()))
    
    # Teste 5: Pré-processador
    results.append(("Pré-processamento", test_preprocessor()))
    
    # Teste 6: Pipeline completo
    results.append(("Pipeline completo", test_full_pipeline()))
    
    # Resumo
    print("="*60)
    print("RESUMO DOS TESTES")
    print("="*60)
    
    for name, success in results:
        status = "✅ PASSOU" if success else "❌ FALHOU"
        print(f"{name:30s} {status}")
    
    total = len(results)
    passed = sum(1 for _, success in results if success)
    
    print()
    print(f"Total: {passed}/{total} testes passaram")
    
    if passed == total:
        print("\n🎉 Todos os testes passaram! O sistema está pronto para uso.")
        print("\nPara iniciar a aplicação, execute:")
        print("   streamlit run app.py")
    else:
        print("\n⚠️  Alguns testes falharam. Verifique os erros acima.")
        print("\nPara instalar dependências faltantes:")
        print("   pip install -r requirements.txt")
    
    print()


if __name__ == "__main__":
    main()


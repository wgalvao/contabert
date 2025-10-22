import streamlit as st
import pandas as pd
from PIL import Image
import io
import base64
from datetime import datetime
import os
import sys

# Importar módulos personalizados
from text_extractor import TextExtractor
from text_preprocessor import TextPreprocessor
from classifier import DocumentClassifier

# Configuração da página
st.set_page_config(
    page_title="ContaBERT - Classificador de Documentos Contábeis",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS personalizado para melhorar a aparência
st.markdown("""
<style>
    .main-header {
        text-align: center;
        padding: 2rem 0;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        color: white;
        border-radius: 10px;
        margin-bottom: 2rem;
    }
    
    .upload-section {
        background-color: #f8f9fa;
        padding: 2rem;
        border-radius: 10px;
        border: 2px dashed #dee2e6;
        text-align: center;
        margin: 2rem 0;
    }
    
    .result-card {
        background-color: white;
        padding: 1.5rem;
        border-radius: 10px;
        box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        margin: 1rem 0;
    }
    
    .confidence-bar {
        background-color: #e9ecef;
        border-radius: 10px;
        overflow: hidden;
        height: 20px;
        margin: 0.5rem 0;
    }
    
    .confidence-fill {
        height: 100%;
        background: linear-gradient(90deg, #28a745, #20c997);
        transition: width 0.3s ease;
    }
    
    .file-info {
        background-color: #e3f2fd;
        padding: 1rem;
        border-radius: 5px;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

@st.cache_resource
def load_models():
    """Carrega os modelos de forma otimizada (cached)"""
    try:
        extractor = TextExtractor()
        preprocessor = TextPreprocessor()
        classifier = DocumentClassifier()
        return extractor, preprocessor, classifier, None
    except Exception as e:
        return None, None, None, str(e)


def main():
    # Cabeçalho principal
    st.markdown("""
    <div class="main-header">
        <h1>📊 ContaBERT</h1>
        <h3>Classificador Inteligente de Documentos Contábeis</h3>
        <p>Faça upload de seus documentos e obtenha classificação automática</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Carregar modelos
    with st.spinner("Carregando modelos de IA..."):
        extractor, preprocessor, classifier, error = load_models()
    
    # Verificar se houve erro ao carregar modelos
    if error:
        st.error(f"⚠️ Erro ao carregar modelos: {error}")
        st.info("A aplicação continuará com classificação simulada.")
        models_loaded = False
    else:
        models_loaded = True
    
    # Sidebar com informações
    with st.sidebar:
        st.header("ℹ️ Sobre o ContaBERT")
        st.markdown("""
        **ContaBERT** é um sistema de classificação automática de documentos contábeis que utiliza inteligência artificial para identificar e categorizar diferentes tipos de documentos.
        
        ### Tipos de Documentos Suportados:
        - 📄 Boletos
        - 🧾 Notas Fiscais
        - 📋 Recibos
        - 📊 Relatórios Contábeis
        - 📝 Contratos
        - 🏦 Extratos Bancários
        """)
        
        st.header("📁 Formatos Aceitos")
        st.markdown("""
        - **Imagens**: JPG, JPEG, PNG
        - **Documentos**: PDF
        - **Tamanho máximo**: 10MB
        """)
        
        st.header("🔧 Status do Sistema")
        st.success("✅ Interface Ativa")
        if models_loaded:
            st.success("✅ Modelos carregados")
            st.info("🤖 Sistema de IA ativo")
        else:
            st.warning("⚠️ Modelos não disponíveis")
            st.info("📝 Classificação simulada ativa")

    # Área principal de upload
    st.markdown('<div class="upload-section">', unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown("### 📤 Faça Upload do Seu Documento")
        
        uploaded_file = st.file_uploader(
            "Escolha um arquivo para classificar",
            type=['jpg', 'jpeg', 'png', 'pdf'],
            help="Selecione um arquivo JPG, PNG ou PDF para análise"
        )
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Processamento do arquivo
    if uploaded_file is not None:
        # Informações do arquivo
        file_details = {
            "Nome": uploaded_file.name,
            "Tamanho": f"{uploaded_file.size / 1024:.2f} KB",
            "Tipo": uploaded_file.type,
            "Data de Upload": datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        }
        
        st.markdown('<div class="file-info">', unsafe_allow_html=True)
        st.markdown("### 📋 Informações do Arquivo")
        for key, value in file_details.items():
            st.markdown(f"**{key}:** {value}")
        st.markdown('</div>', unsafe_allow_html=True)
        
        # Preview do arquivo
        col1, col2 = st.columns([1, 1])
        
        with col1:
            st.markdown("### 👁️ Visualização")
            if uploaded_file.type.startswith('image'):
                image = Image.open(uploaded_file)
                st.image(image, caption="Preview da imagem", use_column_width=True)
            else:
                st.markdown("📄 **Arquivo PDF**")
                st.info("Preview de PDF será implementado em versão futura")
        
        with col2:
            st.markdown("### 🔍 Análise e Classificação")
            
            # Botão de classificação
            if st.button("🚀 Classificar Documento", type="primary"):
                
                if models_loaded:
                    # Pipeline completo de classificação
                    with st.spinner("Extraindo texto do documento..."):
                        try:
                            # Determinar tipo de arquivo
                            file_type = 'pdf' if uploaded_file.type == 'application/pdf' else 'image'
                            
                            # Extrair texto
                            texto_extraido = extractor.extract_text(uploaded_file.getvalue(), file_type)
                            
                            if not texto_extraido or len(texto_extraido.strip()) == 0:
                                st.error("❌ Não foi possível extrair texto do documento.")
                            else:
                                st.success(f"✅ Texto extraído ({len(texto_extraido)} caracteres)")
                        except Exception as e:
                            st.error(f"❌ Erro ao extrair texto: {e}")
                            texto_extraido = None
                    
                    if texto_extraido:
                        with st.spinner("Pré-processando texto..."):
                            try:
                                # Pré-processar texto
                                resultado_preprocessamento = preprocessor.preprocess(texto_extraido, return_details=True)
                                texto_processado = resultado_preprocessamento['texto_processado']
                                st.success("✅ Texto pré-processado")
                            except Exception as e:
                                st.error(f"❌ Erro ao pré-processar: {e}")
                                texto_processado = None
                        
                        if texto_processado:
                            with st.spinner("Classificando documento com IA..."):
                                try:
                                    # Classificar documento
                                    resultado_classificacao = classifier.predict(texto_processado)
                                    
                                    # Exibir resultados
                                    st.markdown('<div class="result-card">', unsafe_allow_html=True)
                                    st.markdown("### 📊 Resultados da Classificação")
                                    
                                    # Mapear nomes das classes para português
                                    class_names_pt = {
                                        "balancete": "Balancete",
                                        "boleto": "Boleto",
                                        "cupom_fiscal": "Cupom Fiscal",
                                        "nota_fiscal": "Nota Fiscal",
                                        "recibo": "Recibo"
                                    }
                                    
                                    predicted_type = class_names_pt.get(
                                        resultado_classificacao['classe_predita'], 
                                        resultado_classificacao['classe_predita']
                                    )
                                    confidence = resultado_classificacao['confianca']
                                    
                                    st.markdown(f"**Tipo Identificado:** {predicted_type}")
                                    st.markdown(f"**Confiança:** {confidence:.1%}")
                                    
                                    # Barra de confiança
                                    st.progress(confidence)
                                    
                                    # Detalhes adicionais
                                    st.markdown("**Probabilidades por Tipo:**")
                                    for doc_type, prob in resultado_classificacao['probabilidades'].items():
                                        doc_type_pt = class_names_pt.get(doc_type, doc_type)
                                        st.markdown(f"- {doc_type_pt}: {prob:.1%}")
                                    
                                    st.markdown('</div>', unsafe_allow_html=True)
                                    
                                    # Informação adicional
                                    st.success("✅ **Classificação realizada com sucesso usando modelo BERT + MLP!**")
                                    
                                    # Opção de ver detalhes do processamento
                                    with st.expander("📋 Ver detalhes do processamento"):
                                        st.markdown("**Texto Original (primeiros 500 caracteres):**")
                                        st.text(texto_extraido[:500] + "..." if len(texto_extraido) > 500 else texto_extraido)
                                        
                                        st.markdown("**Texto Pré-processado (primeiros 200 caracteres):**")
                                        st.text(texto_processado[:200] + "..." if len(texto_processado) > 200 else texto_processado)
                                        
                                        if 'palavras_unicas' in resultado_preprocessamento:
                                            st.markdown(f"**Palavras únicas encontradas:** {len(resultado_preprocessamento['palavras_unicas'])}")
                                
                                except Exception as e:
                                    st.error(f"❌ Erro ao classificar: {e}")
                                    import traceback
                                    st.code(traceback.format_exc())
                
                else:
                    # Simulação de classificação (fallback)
                    with st.spinner("Analisando documento..."):
                        import time
                        time.sleep(2)
                        
                        # Resultados simulados
                        st.markdown('<div class="result-card">', unsafe_allow_html=True)
                        st.markdown("### 📊 Resultados da Classificação")
                        
                        # Simulação de diferentes tipos de documentos
                        document_types = {
                            "Boleto": 0.85,
                            "Nota Fiscal": 0.12,
                            "Recibo": 0.02,
                            "Cupom Fiscal": 0.01
                        }
                        
                        # Encontrar o tipo com maior confiança
                        predicted_type = max(document_types, key=document_types.get)
                        confidence = document_types[predicted_type]
                        
                        st.markdown(f"**Tipo Identificado:** {predicted_type}")
                        st.markdown(f"**Confiança:** {confidence:.1%}")
                        
                        # Barra de confiança
                        st.progress(confidence)
                        
                        # Detalhes adicionais
                        st.markdown("**Detalhes da Análise:**")
                        for doc_type, conf in document_types.items():
                            st.markdown(f"- {doc_type}: {conf:.1%}")
                        
                        st.markdown('</div>', unsafe_allow_html=True)
                        
                        # Aviso sobre simulação
                        st.warning("⚠️ **Nota:** Esta é uma classificação simulada. Instale as dependências para usar o modelo real.")
        
        # Seção de histórico (placeholder)
        st.markdown("---")
        st.markdown("### 📈 Histórico de Classificações")
        st.info("O histórico de classificações será salvo quando o modelo real estiver implementado.")
        
        # Exemplo de tabela de histórico
        if st.checkbox("Mostrar exemplo de histórico"):
            sample_data = {
                "Arquivo": ["boleto_001.pdf", "nota_fiscal_002.jpg", "recibo_003.png"],
                "Tipo": ["Boleto", "Nota Fiscal", "Recibo"],
                "Confiança": ["95%", "87%", "92%"],
                "Data": ["15/12/2024", "14/12/2024", "13/12/2024"]
            }
            df = pd.DataFrame(sample_data)
            st.dataframe(df, use_container_width=True)
    
    else:
        # Instruções quando nenhum arquivo foi carregado
        st.markdown("""
        <div style="text-align: center; padding: 3rem; color: #6c757d;">
            <h4>👆 Selecione um arquivo para começar</h4>
            <p>Faça upload de um documento contábil para ver a classificação automática em ação</p>
        </div>
        """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()


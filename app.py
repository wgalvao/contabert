import streamlit as st
import pandas as pd
from PIL import Image
import io
import base64
from datetime import datetime
import os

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

def main():
    # Cabeçalho principal
    st.markdown("""
    <div class="main-header">
        <h1>📊 ContaBERT</h1>
        <h3>Classificador Inteligente de Documentos Contábeis</h3>
        <p>Faça upload de seus documentos e obtenha classificação automática</p>
    </div>
    """, unsafe_allow_html=True)
    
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
        st.info("⏳ Modelo de IA em desenvolvimento")
        st.warning("⚠️ Classificação simulada")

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
            
            # Simulação de classificação (placeholder)
            if st.button("🚀 Classificar Documento", type="primary"):
                with st.spinner("Analisando documento..."):
                    # Simulação de processamento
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
                        "Contrato": 0.01
                    }
                    
                    # Encontrar o tipo com maior confiança
                    predicted_type = max(document_types, key=document_types.get)
                    confidence = document_types[predicted_type]
                    
                    st.markdown(f"**Tipo Identificado:** {predicted_type}")
                    st.markdown(f"**Confiança:** {confidence:.1%}")
                    
                    # Barra de confiança
                    st.markdown('<div class="confidence-bar">', unsafe_allow_html=True)
                    st.markdown(f'<div class="confidence-fill" style="width: {confidence*100}%"></div>', unsafe_allow_html=True)
                    st.markdown('</div>', unsafe_allow_html=True)
                    
                    # Detalhes adicionais
                    st.markdown("**Detalhes da Análise:**")
                    for doc_type, conf in document_types.items():
                        st.markdown(f"- {doc_type}: {conf:.1%}")
                    
                    st.markdown('</div>', unsafe_allow_html=True)
                    
                    # Aviso sobre simulação
                    st.warning("⚠️ **Nota:** Esta é uma classificação simulada. O modelo real de IA será implementado em breve.")
        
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


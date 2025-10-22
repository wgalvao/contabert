"""
Módulo de extração de texto de PDFs e imagens.
Baseado nos notebooks 01_Create_Dataset_V2.ipynb
"""

import os
import re
from typing import Union
from pathlib import Path
from PIL import Image
import io

try:
    from docling.document_converter import DocumentConverter
    DOCLING_AVAILABLE = True
except ImportError:
    DOCLING_AVAILABLE = False
    print("Warning: docling não está disponível. Instale com: pip install docling")


class TextExtractor:
    """Classe para extrair texto de documentos PDF e imagens"""
    
    def __init__(self):
        """Inicializa o conversor de documentos"""
        if DOCLING_AVAILABLE:
            self.converter = DocumentConverter()
        else:
            self.converter = None
    
    def extract_text_from_image(self, image_path: Union[str, Path, bytes]) -> str:
        """
        Extrai texto de uma imagem usando docling.
        
        Args:
            image_path: Caminho para a imagem ou bytes da imagem
            
        Returns:
            Texto extraído da imagem
        """
        if not DOCLING_AVAILABLE:
            raise ImportError("docling não está instalado. Instale com: pip install docling")
        
        try:
            # Se for bytes, salvar temporariamente
            if isinstance(image_path, bytes):
                temp_path = "/tmp/temp_image.jpg"
                with open(temp_path, 'wb') as f:
                    f.write(image_path)
                image_path = temp_path
            
            # Converter documento para texto
            result = self.converter.convert(str(image_path))
            texto = result.document.export_to_markdown()
            
            # Limpar arquivo temporário se necessário
            if isinstance(image_path, str) and image_path.startswith("/tmp/"):
                try:
                    os.remove(image_path)
                except:
                    pass
            
            return texto
        
        except Exception as e:
            print(f"Erro ao extrair texto da imagem: {e}")
            return ""
    
    def extract_text_from_pdf(self, pdf_path: Union[str, Path, bytes]) -> str:
        """
        Extrai texto de um arquivo PDF usando docling.
        
        Args:
            pdf_path: Caminho para o PDF ou bytes do PDF
            
        Returns:
            Texto extraído do PDF
        """
        if not DOCLING_AVAILABLE:
            raise ImportError("docling não está instalado. Instale com: pip install docling")
        
        try:
            # Se for bytes, salvar temporariamente
            if isinstance(pdf_path, bytes):
                temp_path = "/tmp/temp_document.pdf"
                with open(temp_path, 'wb') as f:
                    f.write(pdf_path)
                pdf_path = temp_path
            
            # Converter documento para texto
            result = self.converter.convert(str(pdf_path))
            texto = result.document.export_to_markdown()
            
            # Limpar arquivo temporário se necessário
            if isinstance(pdf_path, str) and pdf_path.startswith("/tmp/"):
                try:
                    os.remove(pdf_path)
                except:
                    pass
            
            return texto
        
        except Exception as e:
            print(f"Erro ao extrair texto do PDF: {e}")
            return ""
    
    def extract_text(self, file_path: Union[str, Path, bytes], file_type: str = None) -> str:
        """
        Extrai texto de um arquivo (PDF ou imagem).
        
        Args:
            file_path: Caminho para o arquivo ou bytes do arquivo
            file_type: Tipo do arquivo ('pdf', 'image') ou None para detectar automaticamente
            
        Returns:
            Texto extraído do arquivo
        """
        # Detectar tipo de arquivo se não fornecido
        if file_type is None:
            if isinstance(file_path, (str, Path)):
                file_ext = str(file_path).lower().split('.')[-1]
                if file_ext == 'pdf':
                    file_type = 'pdf'
                elif file_ext in ['jpg', 'jpeg', 'png', 'tiff', 'bmp', 'gif']:
                    file_type = 'image'
                else:
                    raise ValueError(f"Tipo de arquivo não suportado: {file_ext}")
            else:
                raise ValueError("file_type deve ser especificado quando file_path é bytes")
        
        # Extrair texto baseado no tipo
        if file_type == 'pdf':
            return self.extract_text_from_pdf(file_path)
        elif file_type == 'image':
            return self.extract_text_from_image(file_path)
        else:
            raise ValueError(f"Tipo de arquivo não suportado: {file_type}")


def processar_documento(arquivo_bytes: bytes, tipo_arquivo: str) -> str:
    """
    Função auxiliar para processar um documento e extrair texto.
    
    Args:
        arquivo_bytes: Bytes do arquivo
        tipo_arquivo: 'pdf' ou 'image'
        
    Returns:
        Texto extraído do documento
    """
    extractor = TextExtractor()
    return extractor.extract_text(arquivo_bytes, tipo_arquivo)


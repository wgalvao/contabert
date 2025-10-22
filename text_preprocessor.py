"""
Módulo de pré-processamento de texto.
Baseado no notebook 02_PreProcessing.ipynb
"""

import re
import nltk
from typing import List, Dict
import pandas as pd

# Download de recursos necessários do NLTK
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt', quiet=True)

try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords', quiet=True)

try:
    nltk.data.find('stemmers/rslp')
except LookupError:
    nltk.download('rslp', quiet=True)

from nltk.corpus import stopwords
from nltk.stem import RSLPStemmer


class TextPreprocessor:
    """Classe para pré-processar texto de documentos contábeis"""
    
    def __init__(self):
        """Inicializa o preprocessador com stopwords e stemmer"""
        self.stopwords = set(stopwords.words('portuguese'))
        self.stemmer = RSLPStemmer()
    
    def to_lowercase(self, texto: str) -> str:
        """
        Converte texto para minúsculas.
        
        Args:
            texto: Texto a ser convertido
            
        Returns:
            Texto em minúsculas
        """
        if not isinstance(texto, str):
            return ""
        return texto.lower()
    
    def remove_numbers_and_special_chars(self, texto: str) -> str:
        """
        Remove números e caracteres especiais do texto.
        
        Args:
            texto: Texto a ser limpo
            
        Returns:
            Texto limpo
        """
        if not isinstance(texto, str):
            return ""
        
        # Remove números
        texto = re.sub(r'\d+', '', texto)
        
        # Remove caracteres especiais
        texto = re.sub(r'---+', '', texto)
        texto = re.sub(r'\.\./-', '', texto)
        texto = re.sub(r'::', '', texto)
        texto = re.sub(r',', '', texto)
        texto = re.sub(r'//', '', texto)
        texto = re.sub(r'##', '', texto)
        texto = re.sub(r'<!-- image -->', '', texto)
        texto = re.sub(r'\n', ' ', texto)  # Substitui quebras de linha por espaço
        texto = re.sub(r'\s+', ' ', texto)  # Remove espaços múltiplos
        
        return texto.strip()
    
    def remove_stopwords(self, texto: str) -> str:
        """
        Remove stopwords do texto.
        
        Args:
            texto: Texto a ser processado
            
        Returns:
            Texto sem stopwords
        """
        if not isinstance(texto, str):
            return ""
        
        palavras = texto.split()
        palavras_filtradas = [palavra for palavra in palavras if palavra not in self.stopwords]
        
        return ' '.join(palavras_filtradas)
    
    def apply_stemming(self, texto: str) -> str:
        """
        Aplica stemming ao texto.
        
        Args:
            texto: Texto a ser processado
            
        Returns:
            Texto com stemming aplicado
        """
        if not isinstance(texto, str):
            return ""
        
        palavras = texto.split()
        palavras_stemmed = [self.stemmer.stem(palavra) for palavra in palavras if palavra]
        
        return ' '.join(palavras_stemmed)
    
    def extract_unique_words(self, texto: str) -> List[str]:
        """
        Extrai palavras únicas do texto.
        
        Args:
            texto: Texto a ser processado
            
        Returns:
            Lista de palavras únicas
        """
        if not isinstance(texto, str):
            return []
        
        palavras = texto.split()
        return list(set(palavras))
    
    def preprocess(self, texto: str, return_details: bool = False) -> Dict[str, str]:
        """
        Executa todo o pipeline de pré-processamento.
        
        Args:
            texto: Texto original a ser processado
            return_details: Se True, retorna todos os passos intermediários
            
        Returns:
            Dicionário com texto processado e opcionalmente passos intermediários
        """
        # Passo 1: Converter para minúsculas
        texto_lower = self.to_lowercase(texto)
        
        # Passo 2: Remover números e caracteres especiais
        texto_limpo = self.remove_numbers_and_special_chars(texto_lower)
        
        # Passo 3: Remover stopwords
        texto_sem_stopwords = self.remove_stopwords(texto_limpo)
        
        # Passo 4: Aplicar stemming
        texto_stemmed = self.apply_stemming(texto_sem_stopwords)
        
        result = {
            'texto_original': texto,
            'texto_processado': texto_stemmed
        }
        
        if return_details:
            result.update({
                'texto_lower': texto_lower,
                'texto_limpo': texto_limpo,
                'texto_sem_stopwords': texto_sem_stopwords,
                'palavras_unicas': self.extract_unique_words(texto_stemmed)
            })
        
        return result
    
    def preprocess_batch(self, textos: List[str]) -> List[str]:
        """
        Processa um lote de textos.
        
        Args:
            textos: Lista de textos a serem processados
            
        Returns:
            Lista de textos processados
        """
        return [self.preprocess(texto)['texto_processado'] for texto in textos]


def preprocessar_texto(texto: str) -> str:
    """
    Função auxiliar para pré-processar um texto.
    
    Args:
        texto: Texto a ser processado
        
    Returns:
        Texto pré-processado
    """
    preprocessor = TextPreprocessor()
    result = preprocessor.preprocess(texto)
    return result['texto_processado']


if __name__ == "__main__":
    # Teste do preprocessador
    texto_teste = """
    RECIBO N° 12345
    Valor: R$ 1.500,00
    Data: 15/10/2024
    Recebi de João da Silva a quantia de mil e quinhentos reais.
    """
    
    preprocessor = TextPreprocessor()
    resultado = preprocessor.preprocess(texto_teste, return_details=True)
    
    print("Texto original:")
    print(resultado['texto_original'])
    print("\nTexto processado:")
    print(resultado['texto_processado'])
    print("\nPalavras únicas:")
    print(resultado['palavras_unicas'])


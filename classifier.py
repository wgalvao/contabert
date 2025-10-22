"""
Módulo de classificação de documentos usando BERT e MLP.
Baseado no notebook 04_Train_BERT_FINAL.ipynb
"""

import os
import numpy as np
import torch
import joblib
from typing import Dict, List, Tuple
import warnings

warnings.filterwarnings('ignore')

try:
    import transformers as ppb
    from transformers import DistilBertModel, DistilBertTokenizer
    TRANSFORMERS_AVAILABLE = True
except ImportError as e:
    TRANSFORMERS_AVAILABLE = False
    print(f"Warning: transformers não está disponível. Erro: {e}")
    print("Instale com: pip install transformers torch")
except Exception as e:
    TRANSFORMERS_AVAILABLE = False
    print(f"Warning: Erro ao importar transformers: {e}")
    print("Instale com: pip install transformers torch")


class DocumentClassifier:
    """Classe para classificar documentos contábeis usando BERT + MLP"""
    
    # Classes de documentos suportadas
    CLASSES = ["balancete", "boleto", "cupom_fiscal", "nota_fiscal", "recibo"]
    
    def __init__(self, model_path: str = "mlp_classifier_model.joblib"):
        """
        Inicializa o classificador.
        
        Args:
            model_path: Caminho para o modelo MLP salvo
        """
        self.model_path = model_path
        self.mlp_model = None
        self.bert_model = None
        self.tokenizer = None
        
        # Carregar modelos
        self._load_models()
    
    def _load_models(self):
        """Carrega o modelo BERT e o classificador MLP"""
        try:
            # Carregar BERT e tokenizador
            if not TRANSFORMERS_AVAILABLE:
                raise ImportError(
                    "A biblioteca 'transformers' não está disponível.\n"
                    "Instale com: pip install transformers torch\n"
                    "Ou execute: pip install -r requirements.txt"
                )
            
            print("Carregando BERT...")
            self.tokenizer = DistilBertTokenizer.from_pretrained('distilbert-base-uncased')
            self.bert_model = DistilBertModel.from_pretrained('distilbert-base-uncased')
            self.bert_model.eval()  # Modo de avaliação
            print("BERT carregado com sucesso!")
            
            # Carregar modelo MLP (MLPClassifier do scikit-learn)
            # O modelo foi treinado usando: from sklearn.neural_network import MLPClassifier
            if os.path.exists(self.model_path):
                print(f"Carregando modelo MLP de {self.model_path}...")
                self.mlp_model = joblib.load(self.model_path)  # MLPClassifier pré-treinado
                print("Modelo MLP carregado com sucesso!")
                print(f"Tipo do modelo: {type(self.mlp_model).__name__}")
            else:
                raise FileNotFoundError(f"Modelo não encontrado em {self.model_path}")
        
        except Exception as e:
            print(f"Erro ao carregar modelos: {e}")
            raise
    
    def _tokenize_text(self, texto: str) -> np.ndarray:
        """
        Tokeniza um texto usando BERT tokenizer.
        
        Args:
            texto: Texto pré-processado
            
        Returns:
            Array numpy com tokens padronizados
        """
        # Tokenizar
        tokens = self.tokenizer.encode(
            texto,
            add_special_tokens=True,
            truncation=True,
            max_length=512
        )
        
        # Padronizar para 512 tokens
        max_len = 512
        if len(tokens) < max_len:
            tokens = tokens + [0] * (max_len - len(tokens))
        else:
            tokens = tokens[:max_len]
        
        return np.array(tokens)
    
    def _extract_bert_features(self, texto: str) -> np.ndarray:
        """
        Extrai features do BERT para um texto.
        
        Args:
            texto: Texto pré-processado
            
        Returns:
            Array numpy com features extraídas do BERT
        """
        # Tokenizar texto
        padded = self._tokenize_text(texto)
        
        # Criar máscara de atenção
        attention_mask = np.where(padded != 0, 1, 0)
        
        # Converter para tensors do PyTorch
        input_ids = torch.tensor([padded])
        attention_mask = torch.tensor([attention_mask])
        
        # Extrair features do BERT
        with torch.no_grad():
            last_hidden_states = self.bert_model(
                input_ids,
                attention_mask=attention_mask
            )
        
        # Capturar o token CLS (primeiro token)
        features = last_hidden_states[0][:, 0, :].numpy()
        
        return features[0]  # Retornar apenas o vetor de features
    
    def predict(self, texto_preprocessado: str) -> Dict[str, any]:
        """
        Classifica um documento.
        
        Args:
            texto_preprocessado: Texto já pré-processado
            
        Returns:
            Dicionário com a predição e probabilidades
        """
        try:
            # Extrair features do BERT
            features = self._extract_bert_features(texto_preprocessado)
            
            # Fazer predição com MLP
            prediction = self.mlp_model.predict([features])[0]
            
            # Obter probabilidades
            probabilities = self.mlp_model.predict_proba([features])[0]
            
            # Criar dicionário de probabilidades por classe
            prob_dict = {
                classe: float(prob) 
                for classe, prob in zip(self.CLASSES, probabilities)
            }
            
            # Ordenar por probabilidade
            prob_dict_sorted = dict(
                sorted(prob_dict.items(), key=lambda x: x[1], reverse=True)
            )
            
            return {
                'classe_predita': prediction,
                'confianca': float(max(probabilities)),
                'probabilidades': prob_dict_sorted
            }
        
        except Exception as e:
            print(f"Erro ao classificar documento: {e}")
            raise
    
    def predict_batch(self, textos_preprocessados: List[str]) -> List[Dict[str, any]]:
        """
        Classifica múltiplos documentos.
        
        Args:
            textos_preprocessados: Lista de textos pré-processados
            
        Returns:
            Lista de dicionários com predições
        """
        results = []
        for texto in textos_preprocessados:
            result = self.predict(texto)
            results.append(result)
        return results


def classificar_documento(texto_preprocessado: str, model_path: str = "mlp_classifier_model.joblib") -> Dict[str, any]:
    """
    Função auxiliar para classificar um documento.
    
    Args:
        texto_preprocessado: Texto já pré-processado
        model_path: Caminho para o modelo MLP
        
    Returns:
        Dicionário com a classificação
    """
    classifier = DocumentClassifier(model_path)
    return classifier.predict(texto_preprocessado)


if __name__ == "__main__":
    # Teste do classificador
    texto_teste = "receb joao silv quanti mil quinhent rea"
    
    try:
        classifier = DocumentClassifier()
        resultado = classifier.predict(texto_teste)
        
        print("Resultado da classificação:")
        print(f"Classe predita: {resultado['classe_predita']}")
        print(f"Confiança: {resultado['confianca']:.2%}")
        print("\nProbabilidades por classe:")
        for classe, prob in resultado['probabilidades'].items():
            print(f"  {classe}: {prob:.2%}")
    
    except Exception as e:
        print(f"Erro ao testar classificador: {e}")


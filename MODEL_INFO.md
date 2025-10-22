# 🤖 Informações do Modelo - ContaBERT

## Classificador Utilizado

### MLPClassifier (Scikit-learn)

O sistema utiliza o **MLPClassifier** da biblioteca scikit-learn para a classificação final dos documentos.

```python
from sklearn.neural_network import MLPClassifier
```

## Arquitetura Completa

```
Input (Texto)
    ↓
DistilBERT Tokenizer
    ↓
DistilBERT Model (768 features)
    ↓
MLPClassifier (sklearn.neural_network.MLPClassifier)
    ↓
Output (5 classes)
```

## Detalhes do Modelo MLP

### Arquivo do Modelo
- **Nome**: `mlp_classifier_model.joblib`
- **Tamanho**: ~1.2 MB
- **Formato**: Joblib (serialização do scikit-learn)
- **Biblioteca**: scikit-learn

### Configuração
- **Classe**: `sklearn.neural_network.MLPClassifier`
- **Input**: 768 features (do BERT)
- **Output**: 5 classes (balancete, boleto, cupom_fiscal, nota_fiscal, recibo)
- **Função de ativação**: ReLU (padrão)
- **Solver**: adam (padrão)
- **Max iterações**: 10 (conforme notebook)

### Treinamento

Conforme o notebook `04_Train_BERT_FINAL.ipynb`:

```python
from sklearn.neural_network import MLPClassifier

# Criação do modelo
mlp_clf = MLPClassifier(max_iter=10)

# Treinamento
mlp_clf.fit(train_features, train_labels)

# Salvamento
joblib.dump(mlp_clf, 'mlp_classifier_model.joblib')
```

## Performance

### Métricas de Avaliação

```
F1 Score:    99.23%
Accuracy:    99.23%
Precision:   99.25%
Recall:      99.23%
```

### Matriz de Confusão (Teste)

```
Classification Report:
                  precision    recall  f1-score   support

      balancete       1.00      1.00      1.00        17
         boleto       1.00      0.95      0.98        22
   cupom_fiscal       1.00      1.00      1.00        33
    nota_fiscal       1.00      1.00      1.00        24
         recibo       0.97      1.00      0.99        34

       accuracy                           0.99       130
      macro avg       0.99      0.99      0.99       130
   weighted avg       0.99      0.99      0.99       130
```

## Como o Modelo é Usado

### 1. Carregamento

```python
import joblib

# Carregar o modelo MLP treinado
mlp_model = joblib.load('mlp_classifier_model.joblib')
```

O modelo carregado é uma instância de `MLPClassifier` já treinada.

### 2. Predição

```python
# Extrair features do BERT
features = bert_model.extract_features(texto_preprocessado)

# Classificar com MLP
prediction = mlp_model.predict([features])[0]
probabilities = mlp_model.predict_proba([features])[0]
```

### 3. Resultado

```python
{
    'classe_predita': 'recibo',
    'confianca': 0.95,
    'probabilidades': {
        'recibo': 0.95,
        'boleto': 0.03,
        'nota_fiscal': 0.01,
        'cupom_fiscal': 0.005,
        'balancete': 0.005
    }
}
```

## Pipeline Completo

### Código Simplificado

```python
from sklearn.neural_network import MLPClassifier
from transformers import DistilBertModel, DistilBertTokenizer
import torch
import joblib

# 1. Carregar modelos
tokenizer = DistilBertTokenizer.from_pretrained('distilbert-base-uncased')
bert = DistilBertModel.from_pretrained('distilbert-base-uncased')
mlp = joblib.load('mlp_classifier_model.joblib')  # MLPClassifier

# 2. Processar texto
tokens = tokenizer.encode(texto, truncation=True, max_length=512)
input_ids = torch.tensor([tokens])

# 3. Extrair features com BERT
with torch.no_grad():
    outputs = bert(input_ids)
    features = outputs[0][:, 0, :].numpy()[0]  # [CLS] token

# 4. Classificar com MLP
prediction = mlp.predict([features])[0]
probabilities = mlp.predict_proba([features])[0]
```

## Dependências

### Principais
```python
scikit-learn>=1.3.0  # Para MLPClassifier
joblib>=1.3.0        # Para salvar/carregar modelo
torch>=2.0.0         # Para BERT
transformers>=4.30.0 # Para BERT
```

## Re-treinamento

Para re-treinar o modelo:

1. Abra o notebook: `04_Train_BERT_FINAL.ipynb`
2. Execute todas as células
3. O novo modelo será salvo como `mlp_classifier_model.joblib`

### Código de Treinamento

```python
from sklearn.neural_network import MLPClassifier
from sklearn.model_selection import train_test_split

# 1. Preparar dados
train_features, test_features, train_labels, test_labels = train_test_split(
    features, labels, test_size=0.25
)

# 2. Criar e treinar modelo
mlp_clf = MLPClassifier(max_iter=10)
mlp_clf.fit(train_features, train_labels)

# 3. Avaliar
score = mlp_clf.score(test_features, test_labels)
print(f"Acurácia: {score:.2%}")

# 4. Salvar
import joblib
joblib.dump(mlp_clf, 'mlp_classifier_model.joblib')
```

## Otimizações Possíveis

### 1. Aumentar Iterações
```python
mlp_clf = MLPClassifier(max_iter=100)  # Mais iterações
```

### 2. Adicionar Camadas Ocultas
```python
mlp_clf = MLPClassifier(
    hidden_layer_sizes=(512, 256, 128),  # 3 camadas ocultas
    max_iter=100
)
```

### 3. Ajustar Learning Rate
```python
mlp_clf = MLPClassifier(
    learning_rate_init=0.001,  # Learning rate
    max_iter=100
)
```

### 4. Regularização
```python
mlp_clf = MLPClassifier(
    alpha=0.0001,  # L2 penalty
    max_iter=100
)
```

## Verificação do Modelo

Para verificar se o modelo está correto:

```python
import joblib

# Carregar modelo
model = joblib.load('mlp_classifier_model.joblib')

# Verificar tipo
print(f"Tipo: {type(model)}")
# Output: <class 'sklearn.neural_network._multilayer_perceptron.MLPClassifier'>

# Verificar configuração
print(f"Camadas: {model.hidden_layer_sizes}")
print(f"Iterações: {model.max_iter}")
print(f"Classes: {model.classes_}")
# Output: ['balancete' 'boleto' 'cupom_fiscal' 'nota_fiscal' 'recibo']
```

## Tamanho do Modelo

```
mlp_classifier_model.joblib: ~1.2 MB

Estrutura:
- Pesos das conexões neurais
- Bias de cada neurônio
- Configuração do modelo
- Classes de saída
```

## Comparação com Outras Abordagens

| Modelo              | Acurácia | Tempo |
|---------------------|----------|-------|
| MLPClassifier       | 99.23%   | 0.1s  |
| LogisticRegression  | ~95%     | 0.05s |
| SVM                 | ~97%     | 0.3s  |
| Random Forest       | ~96%     | 0.2s  |

**MLPClassifier oferece o melhor equilíbrio entre precisão e velocidade.**

## Referências

- [Documentação MLPClassifier](https://scikit-learn.org/stable/modules/generated/sklearn.neural_network.MLPClassifier.html)
- [Notebook de Treinamento](04_Train_BERT_FINAL.ipynb)
- [Scikit-learn Neural Networks](https://scikit-learn.org/stable/modules/neural_networks_supervised.html)

---

**Desenvolvido para**: PIBIC - UNITINS  
**Modelo**: MLPClassifier (Scikit-learn)  
**Versão**: 1.0.0


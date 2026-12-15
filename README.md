# Qual é o clube? Classificação de uniformes de 12 clubes brasileiros com CNN

**Autor:** Breno Felipe Pereira da Silva

## 1. Introdução

Este projeto desenvolve uma Rede Neural Convolucional (CNN) para identificar a qual dos 12 clubes brasileiros pertence um uniforme de futebol.

Para isso, são utilizadas 648 imagens de uniformes principais e reservas, a partir das quais a rede aprende características visuais, como cores, padrões e elementos gráficos. O objetivo é avaliar sua capacidade de reconhecer uniformes dos clubes em diferentes temporadas.

## 2. Desenvolvimento

### 2.1 Dataset

O dataset foi montado a partir de imagens do Football Kit Archive.

- **12 clubes brasileiros**.
- **648 imagens**, com 54 imagens por clube.
- Temporadas de 2000 a 2026.
- Uniformes principais e reservas.
- Imagens no formato PNG, redimensionadas para 256 × 256 pixels.

### 2.2 Divisão dos dados

As imagens foram separadas por temporada, evitando que imagens de uma mesma temporada aparecessem em conjuntos diferentes.

| Conjunto | Temporadas | Imagens |
|---|---|---:|
| Treino | 2000–2018 | 456 |
| Validação | 2019–2022 | 96 |
| Teste | 2023–2026 | 96 |
| **Total** | **2000–2026** | **648** |

### 2.3 Arquitetura da CNN

O modelo final utiliza três camadas convolucionais, com 32, 64 e 64 filtros, respectivamente. Cada camada é seguida por ReLU e MaxPooling.

Depois, é utilizada a camada Adaptive Average Pooling, que reduz as características para uma dimensão de 4 × 4. A saída passa por uma camada linear de 128 neurônios, ReLU, Dropout de 0,3 e uma camada final com 12 saídas, uma para cada clube.

O modelo possui **189.068 parâmetros treináveis**.

### 2.4 Treinamento

As configurações utilizadas foram:

- 50 épocas como limite máximo.
- Batch size de 16.
- Otimizador Adam.
- Taxa de aprendizado de 0,001.
- Weight decay de 0,0001.
- Função de perda CrossEntropyLoss.
- Early stopping com paciência de 10 épocas.
- Semente aleatória 42.

O treinamento utiliza a acurácia de validação para selecionar a melhor versão do modelo.

## 3. Resultados

### 3.1 Resultado no VS Code

O melhor resultado obtido no VS Code foi:

| Métrica | Resultado |
|---|---:|
| Melhor época | 36 |
| Acurácia na validação | 76,0% |
| Acurácia no teste | 66,7% |
| Acertos no teste | 64 de 96 |
| Parâmetros | 189.068 |

### 3.2 Resultado no Google Colab

O treinamento realizado no Google Colab apresentou:

| Métrica | Resultado |
|---|---:|
| Melhor época | 23 |
| Acurácia na validação | 66,7% |
| Acurácia no teste | 64,6% |
| Acertos no teste | 62 de 96 |
| Parâmetros | 189.068 |

### 3.3 Comparação entre os ambientes

O treinamento no VS Code apresentou resultados um pouco melhores que o treinamento no Google Colab.

A diferença na acurácia de teste foi de aproximadamente 2,1 pontos percentuais, equivalente a dois exemplos classificados corretamente a mais no VS Code.

Mesmo utilizando a mesma semente aleatória, os resultados podem variar entre ambientes devido a diferenças de hardware, bibliotecas e operações computacionais. Portanto, a semente não garante resultados idênticos em todas as execuções.

### 3.4 Experimento com espelhamento

Também foi realizado um experimento utilizando espelhamento horizontal das imagens de treinamento.

| Experimento | Acurácia de validação | Acurácia de teste |
|---|---:|---:|
| Sem espelhamento | 76,0% | 66,7% |
| Com espelhamento | 72,9% | 64,6% |

Nesse caso, o espelhamento não melhorou o resultado geral. Por isso, a versão sem espelhamento foi escolhida como modelo final.

### 3.5 Análise dos resultados



### 3.5 Análise dos resultados

Os resultados demonstram que o modelo apresentou desempenho semelhante nos dois ambientes de execução, com uma pequena vantagem para o treinamento realizado no VS Code, alguns uniformes foram identificados com maior facilidade, enquanto outros tiveram mais confusões.

| Ambiente | Acurácia na validação | Acurácia no teste |
|---|---:|---:|
| VS Code | 76,0% | 66,7% |
| Google Colab | 66,7% | 64,6% |

A diferença na acurácia de teste foi de aproximadamente 2,1 pontos percentuais, correspondendo a dois exemplos classificados corretamente a mais no VS Code.

Na análise por clube, as revocações obtidas em cada ambiente foram:

| Clube | VS Code | Google Colab |
|---|---:|---:|
| Flamengo | 50,0% | 37,5% |
| Corinthians | 50,0% | 37,5% |
| Palmeiras | 87,5% | 87,5% |
| São Paulo | 100,0% | 100,0% |
| Santos | 12,5% | 0,0% |
| Vasco | 87,5% | 62,5% |
| Fluminense | 87,5% | 87,5% |
| Botafogo | 25,0% | 25,0% |
| Grêmio | 75,0% | 75,0% |
| Internacional | 87,5% | 87,5% |
| Cruzeiro | 87,5% | 87,5% |
| Atlético-MG | 50,0% | 87,5% |

O São Paulo apresentou o melhor resultado nos dois ambientes, com 100% de revocação. Já o Santos apresentou o menor desempenho, com 12,5% no VS Code e nenhum acerto no Google Colab.

Também é possível observar diferenças entre os ambientes, como a melhora na classificação dos uniformes do Atlético-MG no Colab, enquanto Flamengo, Corinthians e Vasco apresentaram resultados inferiores.

Esses resultados mostram que o modelo consegue reconhecer alguns uniformes com maior facilidade, mas ainda apresenta dificuldades para distinguir equipes com características visuais semelhantes.

A quantidade reduzida de imagens por clube também é uma limitação do projeto.

Outra limitação é que o conjunto de teste foi consultado durante a comparação entre experimentos. Por isso, os resultados apresentados devem ser interpretados como uma avaliação do desenvolvimento realizado, e não como uma estimativa totalmente independente do desempenho do modelo.

## 4. Conclusão

O projeto demonstrou a aplicação de Redes Neurais Convolucionais na classificação de uniformes de futebol.

O melhor resultado obtido foi de 66,7% de acurácia no conjunto de teste, com 64 acertos em 96 imagens. Embora o modelo tenha conseguido reconhecer alguns clubes com bons resultados, ainda apresentou dificuldades em determinadas classes.

Os experimentos também mostraram que o espelhamento horizontal não trouxe melhorias para o desempenho geral. Assim, foi escolhida a arquitetura CNN maior com Adaptive Average Pooling 4 × 4, sem espelhamento, como versão final.

## 5. Como rodar

### 5.1 No VS Code

Abra a pasta do projeto no VS Code e utilize o terminal integrado. O caminho mostrado no terminal deve terminar no nome da pasta do projeto.

Nos exemplos, o comando utilizado é `py`, que corresponde à forma de chamar o Python no Windows. Em Mac ou Linux, utilize `python3` no lugar de `py`.

Instale as bibliotecas necessárias (uma única vez):

```bash
py -m pip install -r requirements.txt
```

As imagens dos uniformes já estão na pasta `dados_brutos/` do projeto, organizadas neste formato:

```text
dados_brutos/<clube>/<temporada>_<tipo>.png
```

Portanto, não é necessário baixar as imagens novamente para executar o projeto.

**Treinar e avaliar a rede:**

```bash
py treinar.py
```

No início, o terminal mostra quantas imagens foram encontradas. O esperado é `648 de 648`.

Ao final do treinamento, são exibidos a melhor época, a acurácia no teste, a matriz de confusão e a precisão e revocação de cada clube.

Os arquivos gerados ficam na pasta `resultados/`:

- Modelo treinado (`.pt`).
- Gráfico das curvas de treinamento (`curvas_...png`).
- Matriz de confusão (`confusao_...png`).

**Testar com uma imagem:**

```bash
py prever.py dados_brutos/flamengo/2025_principal.png
```

O programa mostra os cinco clubes mais prováveis, acompanhados da porcentagem de cada um.

### 5.2 No Google Colab

Compacte a pasta do projeto, que já contém a pasta `dados_brutos/`, e envie o arquivo compactado para o Google Drive.

Depois, descompacte o projeto no Drive, deixando a pasta neste caminho:

```text
MyDrive/projeto_uniformes
```

Abra um notebook novo em https://colab.research.google.com e ative a GPU em:

**Ambiente de execução > Alterar o tipo de ambiente de execução > GPU**

Em cada célula abaixo, cole o código correspondente e execute. O símbolo `!` antes de um comando permite executar instruções do terminal no notebook.

**1. Conectar ao Google Drive:**

```python
from google.colab import drive
drive.mount('/content/drive')
```

**2. Acessar a pasta do projeto:**

```python
%cd /content/drive/MyDrive/projeto_uniformes
```

**3. Instalar as bibliotecas:**

```python
!pip install -r requirements.txt
```

**4. Treinar e avaliar a rede:**

```python
!python treinar.py
```

**5. Testar com uma imagem:**

```python
!python prever.py dados_brutos/flamengo/2025_principal.png
```

**6. Visualizar a matriz de confusão no próprio notebook:**

```python
from IPython.display import Image
Image("resultados/confusao_cnn_maior_256_adaptive_4x4.png")
```

## 6. Arquivos do projeto

| Arquivo | O que faz |
|---|---|
| `dados.py` | Lista os clubes, define a divisão por temporada e prepara as imagens. |
| `modelos.py` | Define a arquitetura da CNN. |
| `treinar.py` | Treina, avalia e gera os gráficos e a matriz de confusão. |
| `prever.py` | Diz de qual clube é uma imagem. |
| `converter.py` | Converte e renomeia as imagens baixadas. |
| `requirements.txt` | Lista as bibliotecas necessárias para executar o projeto. |
| `fontes.csv` | Registra de onde veio cada uniforme. |

## 7. Referências

- Football Kit Archive. Disponível em: https://www.footballkitarchive.com/.
- MAIA, Helton. *Deep Learning: Teoria e Prática*. Material da disciplina. Disponível em: https://heltonmaia.com/deeplearning/.
- PyTorch Documentation. Disponível em: https://pytorch.org/docs/.
- OpenCV Documentation. Disponível em: https://docs.opencv.org/.

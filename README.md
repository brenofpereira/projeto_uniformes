# Qual é o clube? Classificação de uniformes dos 12 maiores clubes do Brasil com CNN

Trabalho da Unidade III — Aprendizado Profundo 2026.2
Autor: _(Breno Felipe Pereira da Silva)_

---

## 1. Introdução

A ideia deste trabalho é: mostrar a foto de uma camisa de futebol para o computador e ele dizer de qual clube ela é.
Para isso, treinei redes neurais convolucionais (CNNs), que são o tipo de rede mais usado para trabalhar com imagens.

Escolhi os 12 maiores clubes do Brasil: Flamengo, Corinthians, Palmeiras, São Paulo, Santos, Vasco, Fluminense,
Botafogo, Grêmio, Internacional, Cruzeiro e Atlético-MG. Cada clube é uma "classe", ou seja, uma das 12 respostas possíveis.

**Para que serve?** Um classificador assim poderia ajudar a organizar automaticamente acervos e lojas de camisas de futebol,
identificando o clube de cada uniforme a partir de uma foto.

## 2. Como o trabalho foi feito

### 2.1 Os dados

- **O que foi coletado:** o uniforme principal e o reserva de cada clube, de 17 temporadas (2010 a 2026).
  As imagens vieram do site Football Kit Archive, e o link de cada uma está no arquivo `fontes.csv`.
- **Quantidade:** 12 clubes × 17 temporadas × 2 uniformes = 408 imagens, ou seja, 34 por clube.
- **Preparo das imagens:** todas foram transformadas em quadrados de 64×64 pixels, com fundo branco onde a imagem era transparente.
  Assim a rede recebe sempre imagens do mesmo tamanho.
- **Como separei treino, validação e teste:** a divisão foi feita por temporada.

| Para que serve | Temporadas | Imagens por clube | Total |
|---|---|---|---|
| Treino (a rede aprende com elas) | 2010 a 2018 | 18 | 216 |
| Validação (acompanho o treino) | 2019 a 2022 | 8 | 96 |
| Teste (nota final) | 2023 a 2026 | 8 | 96 |

  Para o teste ser justo fiz assim: a rede aprende com os uniformes mais antigos e é testada em uniformes mais novos,
  que ela nunca viu. Se eu tivesse misturado as temporadas, ela poderia "acertar" só porque já conhecia a imagem.
  Isso também deixa o teste mais difícil, porque o treino termina em 2018 e os uniformes mudam bastante com os anos.
- **Truque para aumentar os dados:** cada imagem de treino também entra espelhada (de trás para frente), o que dobra
  os exemplos de treino sem precisar de novas fotos.

### 2.2 As redes

Treinei duas CNNs e comparei o resultado das duas (arquivo `modelos.py`). Uma CNN funciona assim: filtros (convoluções) passam
pela imagem procurando padrões, como cores, listras e bordas; uma etapa de *pooling* diminui a imagem guardando o que
importa; no fim, uma camada decide qual clube é.

- **CNN simples:** 2 blocos de convolução, seguidos de uma camada de decisão.
- **CNN maior:** 3 blocos de convolução, seguidos de uma camada de decisão um pouco maior.
- As duas usam *dropout*, que "desliga" alguns neurônios durante o treino para a rede não decorar os exemplos.

No treino, a rede tenta acertar os clubes das imagens de treino. A **perda** mede o tamanho do erro, e o otimizador
(*Adam*) ajusta a rede aos poucos para diminuir esse erro. Cada rede treinou por 50 épocas, e uma época é uma passada completa
por todas as imagens de treino (arquivo `treinar.py`).

## 3. Resultados

Estes resultados são do treino com as 408 imagens: treino em 2010–2018, validação em 2019–2022 e teste em 2023–2026
(96 uniformes de teste, 8 por clube). Cada rede treinou por 50 épocas. Acertar ao acaso entre 12 clubes daria cerca de 8% de acurácia.

**Resumo:** TODO

### 3.1 Quantos uniformes cada rede acertou

A **acurácia** é a porcentagem de acertos. No teste, são 96 uniformes de 2023 a 2026 que a rede nunca tinha visto.

| Rede | Parâmetros | Acurácia no treino | Acurácia na validação | Acurácia no teste |
|---|---|---|---|---|
| CNN simples | TODO | TODO | TODO | TODO |
| CNN maior | TODO | TODO | TODO | TODO |

TODO: comparar as duas redes.

**Comparação com o primeiro experimento.** Antes de ampliar o dataset, fiz um primeiro experimento com 192 imagens (2019 a 2026),
treinando em 2019–2022 e testando em 2025–2026 (48 uniformes). As acurácias no teste foram de 52% na CNN simples e de 58% na CNN maior,
e o Botafogo não foi reconhecido em nenhum uniforme de teste. TODO: dizer se aumentar o dataset ajudou. Os conjuntos de teste
são diferentes (2025–2026 contra 2023–2026), então a comparação é apenas aproximada.

### 3.2 O que aconteceu durante o treino

Os gráficos mostram, de um lado, a **perda** (o tamanho do erro, que quanto menor melhor) e, do outro, a **acurácia**
(a porcentagem de acertos), tanto nas imagens de treino quanto nas de validação.

TODO: descrever as curvas (se a acurácia de treino chega a 100%, se a perda de validação sobe, em qual época a rede para de melhorar).

**CNN simples**

![Curvas da CNN simples](resultados/curvas_cnn_simples.png)

**CNN maior**

![Curvas da CNN maior](resultados/curvas_cnn_maior.png)

### 3.3 Onde a rede errou: a matriz de confusão

A matriz de confusão mostra, para cada clube, o que a rede respondeu. Cada linha é o clube verdadeiro e cada
coluna é o clube que a rede escolheu. Os números na diagonal são acertos, e o resto são erros. Como cada clube tem
8 uniformes no teste, o máximo em cada linha é 8.

**CNN simples**

![Matriz de confusão da CNN simples](resultados/confusao_cnn_simples.png)

**CNN maior**

![Matriz de confusão da CNN maior](resultados/confusao_cnn_maior.png)

TODO: dizer quais clubes mais acertaram, quais foram mais confundidos e entre quais clubes (principalmente Botafogo e Corinthians).

### 3.4 Resultado por clube


## 4. Como rodar (VS Code)

Abra a pasta do projeto no VS Code e use o terminal dele (o caminho mostrado no terminal deve terminar no nome da pasta do projeto).
Nos exemplos, o comando é `py`, que é como o Python é chamado no Windows. Em Mac ou Linux, use `python3` no lugar de `py`.

Instale as bibliotecas (uma vez só):

```bash
py -m pip install -r requirements.txt
```

1. Coloque as imagens em `dados_brutos/<clube>/` com o nome `<temporada>_<tipo>.png`, por exemplo
   `dados_brutos/flamengo/2025_principal.png` e `dados_brutos/flamengo/2025_reserva.png`.
   Se as imagens foram baixadas com nomes como `flamengo-2023-principal.avif`, coloque todas na pasta `baixadas/` e rode
   `py converter.py`. Ele converte para PNG e coloca cada imagem na pasta e com o nome certos.
2. Treine e avalie as duas redes: `py treinar.py`. O terminal mostra no começo se faltou algum uniforme (o esperado é 408 de 408).
   Os gráficos e relatórios ficam na pasta `resultados/`.
3. Teste com uma imagem (usa a CNN maior treinada pelo `treinar.py`): `py prever.py dados_brutos/flamengo/2025_principal.png`.
   O programa mostra os 5 clubes mais prováveis, com a porcentagem de cada um.

## 5. Arquivos do projeto

| Arquivo | O que faz |
|---|---|
| `dados.py` | lista os clubes, define a divisão por temporada e prepara as imagens |
| `modelos.py` | define as duas CNNs |
| `treinar.py` | treina, avalia e gera os gráficos e relatórios |
| `prever.py` | diz de qual clube é uma imagem |
| `converter.py` | converte e renomeia as imagens baixadas |
| `gerar_dados_falsos.py` | cria imagens falsas só para testar o código |
| `fontes.csv` | de onde veio cada uniforme |

## 6. Referências

- Football Kit Archive. Disponível em: https://www.footballkitarchive.com/.
- MAIA, Helton. *Deep Learning: Teoria e Prática*. Material da disciplina. Disponível em: https://heltonmaia.com/deeplearning/.
- PyTorch Documentation. Disponível em: https://pytorch.org/docs/.
- OpenCV Documentation. Disponível em: https://docs.opencv.org/.
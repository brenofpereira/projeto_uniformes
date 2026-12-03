import os
import sys

import matplotlib.pyplot as plt
import numpy as np
import torch
import torch.nn as nn
from sklearn.metrics import ConfusionMatrixDisplay, confusion_matrix
from torch.utils.data import DataLoader, TensorDataset

from dados import CLUBES, PASTA, carregar_dados
from modelos import MODELOS

EPOCAS = 50
ESPELHAR = True

torch.manual_seed(42)
dispositivo = 'cuda' if torch.cuda.is_available() else 'cpu'
os.makedirs("resultados", exist_ok=True)

pasta = sys.argv[1] if len(sys.argv) > 1 else PASTA
dados = carregar_dados(pasta)
for conjunto in dados:
    x, y = dados[conjunto]
    dados[conjunto] = (x.to(dispositivo), y.to(dispositivo))

x_treino, y_treino = dados["treino"]
if ESPELHAR:
    x_treino = torch.cat([x_treino, x_treino.flip(3)])
    y_treino = torch.cat([y_treino, y_treino])
lotes = DataLoader(TensorDataset(x_treino, y_treino), batch_size=16, shuffle=True)

perda_fn = nn.CrossEntropyLoss()


def avaliar(modelo, x, y):
    modelo.eval()
    with torch.no_grad():
        saida = modelo(x)
        perda = perda_fn(saida, y).item()
        acuracia = (saida.argmax(dim=1) == y).float().mean().item()
    modelo.train()
    return perda, acuracia


for nome, criar_modelo in MODELOS.items():
    print(f"\n=== {nome} ===")
    modelo = criar_modelo().to(dispositivo)
    print("Parametros:", sum(p.numel() for p in modelo.parameters()))
    otimizador = torch.optim.Adam(modelo.parameters(), lr=0.001)

    perdas_treino, perdas_val, acc_treino, acc_val = [], [], [], []
    for epoca in range(EPOCAS):
        for x, y in lotes:
            saida = modelo(x)
            perda = perda_fn(saida, y)
            otimizador.zero_grad()
            perda.backward()
            otimizador.step()

        p_tr, a_tr = avaliar(modelo, x_treino, y_treino)
        p_va, a_va = avaliar(modelo, *dados["validacao"])
        perdas_treino.append(p_tr)
        perdas_val.append(p_va)
        acc_treino.append(a_tr)
        acc_val.append(a_va)
        if (epoca + 1) % 10 == 0:
            print(f"epoca {epoca + 1}: perda treino {p_tr:.3f} | acc treino {a_tr:.2f} | acc validacao {a_va:.2f}")

    torch.save(modelo.state_dict(), f"resultados/{nome}.pt")

    x_teste, y_teste = dados["teste"]
    modelo.eval()
    with torch.no_grad():
        previsto = modelo(x_teste).argmax(dim=1)
    modelo.train()
    acuracia_teste = (previsto == y_teste).float().mean().item()
    print(f"Acuracia no teste: {acuracia_teste:.3f}")

    cm = confusion_matrix(y_teste.cpu(), previsto.cpu(), labels=list(range(len(CLUBES))))
    precisao = cm.diagonal() / np.maximum(cm.sum(axis=0), 1)
    revocacao = cm.diagonal() / np.maximum(cm.sum(axis=1), 1)
    for i, clube in enumerate(CLUBES):
        print(f"{clube:15s} precisao {precisao[i]:.2f}  revocacao {revocacao[i]:.2f}")

    fig, eixos = plt.subplots(1, 2, figsize=(10, 4))
    eixos[0].plot(perdas_treino, label="treino")
    eixos[0].plot(perdas_val, label="validacao")
    eixos[0].set_title("Perda")
    eixos[0].legend()
    eixos[1].plot(acc_treino, label="treino")
    eixos[1].plot(acc_val, label="validacao")
    eixos[1].set_title("Acuracia")
    eixos[1].legend()
    plt.savefig(f"resultados/curvas_{nome}.png")
    plt.close()

    fig, eixo = plt.subplots(figsize=(8, 8))
    ConfusionMatrixDisplay(cm, display_labels=CLUBES).plot(ax=eixo, cmap="Blues", xticks_rotation=60)
    plt.tight_layout()
    plt.savefig(f"resultados/confusao_{nome}.png")
    plt.close()

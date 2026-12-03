import torch.nn as nn
from dados import CLUBES, TAMANHO

def criar_cnn_simples():
    return nn.Sequential(
        nn.Conv2d(3, 16, 3, padding='same'), nn.ReLU(),
        nn.MaxPool2d(2),
        nn.Conv2d(16, 32, 3, padding='same'), nn.ReLU(),
        nn.MaxPool2d(2),
        nn.Flatten(),
        nn.Linear(32 * (TAMANHO // 4) ** 2, 64), nn.ReLU(),
        nn.Dropout(0.2),
        nn.Linear(64, len(CLUBES)))


def criar_cnn_maior():
    return nn.Sequential(
        nn.Conv2d(3, 16, 3, padding='same'), nn.ReLU(),
        nn.MaxPool2d(2),
        nn.Conv2d(16, 32, 3, padding='same'), nn.ReLU(),
        nn.MaxPool2d(2),
        nn.Conv2d(32, 64, 3, padding='same'), nn.ReLU(),
        nn.MaxPool2d(2),
        nn.Flatten(),
        nn.Linear(64 * (TAMANHO // 8) ** 2, 128), nn.ReLU(),
        nn.Dropout(0.3),
        nn.Linear(128, len(CLUBES)))


MODELOS = {"cnn_simples": criar_cnn_simples, "cnn_maior": criar_cnn_maior}
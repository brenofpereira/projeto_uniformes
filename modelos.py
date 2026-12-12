import torch.nn as nn
from dados import CLUBES

def criar_cnn_maior():
    return nn.Sequential(
        nn.Conv2d(3, 32, 3, padding='same'), nn.ReLU(),
        nn.MaxPool2d(2),
        nn.Conv2d(32, 64, 3, padding='same'), nn.ReLU(),
        nn.MaxPool2d(2),
        nn.Conv2d(64, 64, 3, padding='same'), nn.ReLU(),
        nn.MaxPool2d(2),
        nn.AdaptiveAvgPool2d((4, 4)),
        nn.Flatten(),
        nn.Linear(64 * 4 * 4, 128), nn.ReLU(),
        nn.Dropout(0.3),
        nn.Linear(128, len(CLUBES))
    )

MODELOS = {"cnn_maior": criar_cnn_maior}
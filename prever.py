import sys
import torch

from dados import CLUBES, ler_imagem
from modelos import MODELOS

caminho = sys.argv[1]
nome = sys.argv[2] if len(sys.argv) > 2 else "cnn_maior"

x = ler_imagem(caminho)
if x is None:
    raise SystemExit("Nao consegui abrir a imagem.")

modelo = MODELOS[nome]()
modelo.load_state_dict(torch.load(f"resultados/{nome}.pt", map_location="cpu"))
modelo.eval()

with torch.no_grad():
    probabilidades = torch.softmax(modelo(x.unsqueeze(0)), dim=1)[0]

for i in probabilidades.argsort(descending=True)[:5]:
    print(f"{CLUBES[i]:15s} {probabilidades[i] * 100:5.1f}%")
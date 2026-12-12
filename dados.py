import os
import cv2
import numpy as np
import torch
from PIL import Image

CLUBES = [
    "flamengo", "corinthians", "palmeiras", "sao_paulo", "santos", "vasco",
    "fluminense", "botafogo", "gremio", "internacional", "cruzeiro", "atletico_mg",
]

TIPOS = ["principal", "reserva"]

DIVISAO = {ano: "treino" for ano in range(2000, 2019)}
DIVISAO.update({ano: "validacao" for ano in range(2019, 2023)})
DIVISAO.update({ano: "teste" for ano in range(2023, 2027)})

TAMANHO = 256
PASTA = "dados_brutos"


def ler_imagem(caminho):
    img = cv2.imdecode(np.fromfile(caminho, dtype=np.uint8), cv2.IMREAD_UNCHANGED)

    if img is None:
        try:
            pil = Image.open(caminho).convert("RGBA")
        except Exception:
            return None

        img = cv2.cvtColor(np.array(pil), cv2.COLOR_RGBA2BGRA)

    if img.ndim == 2:
        img = cv2.cvtColor(img, cv2.COLOR_GRAY2BGR)

    if img.shape[2] == 4:
        alfa = img[:, :, 3:4] / 255.0
        img = (img[:, :, :3] * alfa + 255 * (1 - alfa)).astype(np.uint8)

    rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    altura, largura = rgb.shape[:2]
    lado = max(altura, largura)

    cima = (lado - altura) // 2
    esquerda = (lado - largura) // 2

    rgb = cv2.copyMakeBorder(
        rgb,
        cima,
        lado - altura - cima,
        esquerda,
        lado - largura - esquerda,
        cv2.BORDER_CONSTANT,
        value=(255, 255, 255)
    )

    rgb = cv2.resize(rgb, (TAMANHO, TAMANHO))

    x = torch.from_numpy(rgb).permute(2, 0, 1)

    return x.float() / 255


def carregar_dados(pasta=PASTA):
    imagens = {"treino": [], "validacao": [], "teste": []}
    rotulos = {"treino": [], "validacao": [], "teste": []}
    faltando = []

    for indice, clube in enumerate(CLUBES):
        pasta_clube = os.path.join(pasta, clube)
        arquivos = sorted(os.listdir(pasta_clube)) if os.path.isdir(pasta_clube) else []

        for ano, conjunto in DIVISAO.items():
            for tipo in TIPOS:
                achou = False

                for nome in arquivos:
                    if nome.startswith(f"{ano}_{tipo}") and nome.lower().endswith((".png", ".jpg", ".jpeg", ".webp")):
                        x = ler_imagem(os.path.join(pasta_clube, nome))

                        if x is None:
                            print("Nao consegui abrir:", nome)
                            continue

                        imagens[conjunto].append(x)
                        rotulos[conjunto].append(indice)
                        achou = True

                if not achou:
                    faltando.append(f"{clube} {ano} {tipo}")

    total = len(CLUBES) * len(DIVISAO) * len(TIPOS)

    print(f"Uniformes encontrados: {total - len(faltando)} de {total}")

    if faltando:
        print("Faltando:", ", ".join(faltando))

    dados = {}

    for conjunto in imagens:
        if len(imagens[conjunto]) == 0:
            raise SystemExit(f"Nenhuma imagem no conjunto {conjunto}. Confira a pasta {pasta}.")

        dados[conjunto] = (
            torch.stack(imagens[conjunto]),
            torch.tensor(rotulos[conjunto])
        )

        print(conjunto, ":", len(rotulos[conjunto]), "imagens")

    return dados
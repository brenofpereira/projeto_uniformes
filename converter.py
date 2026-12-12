import os
import sys
from PIL import Image
from dados import CLUBES, TIPOS

origem = sys.argv[1] if len(sys.argv) > 1 else "baixadas"
destino = "dados_brutos"

APELIDOS = {
    "atletico_mineiro": "atletico_mg",
    "vasco_da_gama": "vasco",
    "sc_corinthians_paulista": "corinthians",
    "cruzeiro_ec": "cruzeiro",
    "gremio_fbpa": "gremio",
    "sc_internacional": "internacional",
    "santos_fc": "santos",
    "sao_paulo_fc": "sao_paulo"
}

TIPOS_SITE = {
    "home": "principal",
    "away": "reserva"
}

convertidos = 0

for nome in sorted(os.listdir(origem)):
    if nome.startswith("."):
        continue

    base = os.path.splitext(nome)[0]
    partes = base.lower().rsplit("-", 2)

    if len(partes) != 3:
        print("Nome fora do padrao, ignorado:", nome)
        continue

    clube, ano, tipo = partes

    clube = clube.replace("-", "_")
    clube = APELIDOS.get(clube, clube)
    tipo = TIPOS_SITE.get(tipo, tipo)

    if clube not in CLUBES or tipo not in TIPOS or not ano.isdigit():
        print("Clube, ano ou tipo nao reconhecido, ignorado:", nome)
        continue

    pasta = os.path.join(destino, clube)
    os.makedirs(pasta, exist_ok=True)

    try:
        img = Image.open(os.path.join(origem, nome))
        img.save(os.path.join(pasta, f"{ano}_{tipo}.png"))
        convertidos += 1
    except Exception as erro:
        print("Falhou:", nome, "-", erro)

print(f"{convertidos} imagens convertidas para a pasta {destino}")
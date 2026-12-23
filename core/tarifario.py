import json
from pathlib import Path


def cargar():
    datos = json.loads(Path(__file__).with_name("tarifario.json").read_text(encoding="utf-8"))
    for item in datos:
        item["clp"] = f"${item['precio']:,}".replace(",", ".")
    return datos


TARIFARIO = cargar()
POR_CODIGO = {item["codigo"]: item for item in TARIFARIO}

import json

import os

from models.evento import Evento

CAMINHO_ARQUIVO = os.path.join(os.path.dirname(__file__), "..", "dados", "eventos.json")

def _carregar_dados() -> list[dict]:
    if not os.path.exists(CAMINHO_ARQUIVO):
        return []
    with open(CAMINHO_ARQUIVO, "r", encoding = "utf-8") as arquivo:
        return json.load(arquivo)
    
def _salvar_dados(dados: list[dict]) -> None:
        caminho_temp = CAMINHO_ARQUIVO + ".tmp"
        with open(caminho_temp, "w", encoding = "utf-8") as arquivo:
             json.dump(dados, arquivo, ensure_ascii = False, indent = 2)
        os.replace(caminho_temp, CAMINHO_ARQUIVO)

def salvar_evento(evento: Evento) -> None:
     dados = _carregar_dados()
     dados.append(evento.para_dict())
     _salvar_dados(dados)

def listar_eventos() -> list[Evento]:
     dados = _carregar_dados()
     return [Evento.de_dict(item) for item in dados]


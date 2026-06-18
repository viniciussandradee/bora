from uuid import uuid4

from models.evento import Evento, Porte

from persistencia import eventos_persistencia as persistencia

def criar_evento(nome: str, data_inicio: str, data_fim: str, local: str, porte: str, descricao: str = "") -> Evento:

    from datetime import date
    evento = Evento(
        id = str(uuid4()),
        nome = nome,
        data_inicio = date.fromisoformat(data_inicio),
        data_fim = date.fromisoformat(data_fim),
        local = local,
        porte = Porte(porte),
        descricao = descricao
    )
    persistencia.salvar_evento(evento)
    return evento

def listar_eventos() -> list[Evento]:
    return persistencia.listar_eventos()
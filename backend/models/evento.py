from dataclasses import dataclass, field

from datetime import date

from enum import Enum

class Porte(Enum):
    PEQUENO = "pequeno"
    MEDIO = "medio"
    GRANDE = "grande"

@dataclass
class Evento:
    nome: str
    data_inicio: date
    data_fim: date
    local: str
    porte: Porte
    descricao: str = ""
    id: str = field(default_factory = str)

    def para_dict(self) -> dict:
        return {
            "id": self.id,
            "nome": self.nome,
            "data_inicio": self.data_inicio.isoformat(),
            "data_fim": self.data_fim.isoformat(),
            "local": self.local,
            "porte": self.porte.value,
            "descricao": self.descricao 
        }
    @classmethod
    def de_dict(cls, dados: dict) -> "Evento":
        return cls(
            id = dados["id"],
            nome = dados["nome"],
            data_inicio = date.fromisoformat(dados["data_inicio"]),
            data_fim = date.fromisoformat(dados["data_fim"]),
            local = dados["local"],
            porte = Porte(dados["porte"]),
            descricao = dados.get("descricao", "")
        )
    
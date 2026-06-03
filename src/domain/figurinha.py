from datetime import datetime
from enum import Enum


class TipoFigurinha(Enum):
    COMUM = "comum"
    BRILHANTE = "brilhante"
    LEGENDS_OURO = "legends_ouro"
    LEGENDS_BRONZE = "legends_bronze"


class PosicaoJogador(Enum):
    GOLEIRO = "Goleiro"
    ZAGUEIRO = "Zagueiro"
    MEIO_CAMPISTA = "Meio-campista"
    ATACANTE = "Atacante"


class Figurinha:
    def __init__(
        self,
        numero: str,
        tipo: str,
        posicao: str,
        id: int = None,
        created_at: datetime = None,
        updated_at: datetime = None,
    ):
        self.id = id
        self.numero = numero
        self.tipo = tipo
        self.posicao = posicao
        self.created_at = created_at or datetime.now()
        self.updated_at = updated_at or datetime.now()

    def to_dict(self):
        return {
            "id": self.id,
            "numero": self.numero,
            "tipo": self.tipo,
            "posicao": self.posicao,
            "created_at": self.created_at.isoformat(),
            "updated_at": self.updated_at.isoformat(),
        }

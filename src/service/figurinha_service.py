from typing import List, Optional
from datetime import datetime
from src.domain.figurinha import Figurinha, TipoFigurinha, PosicaoJogador
from src.domain.exceptions import (
    CampoObrigatorioException,
    TipoInvalidoException,
    PosicaoInvalidaException,
    FigurinhaNotFoundException,
)
from src.repository.interface import FiguerinhaRepositoryInterface


class FiguerinhaService:
    """Serviço de negócio para figurinhas"""

    def __init__(self, repository: FiguerinhaRepositoryInterface):
        self.repository = repository

    def _validar_tipo(self, tipo: str) -> None:
        """Valida se o tipo é válido"""
        tipos_validos = [t.value for t in TipoFigurinha]
        if tipo not in tipos_validos:
            raise TipoInvalidoException(
                f"Tipo '{tipo}' inválido. Válidos: {', '.join(tipos_validos)}"
            )

    def _validar_posicao(self, posicao: str) -> None:
        """Valida se a posição é válida"""
        posicoes_validas = [p.value for p in PosicaoJogador]
        if posicao not in posicoes_validas:
            raise PosicaoInvalidaException(
                f"Posição '{posicao}' inválida. Válidas: {', '.join(posicoes_validas)}"
            )

    def criar_figurinha(self, numero: str, tipo: str, posicao: str) -> Figurinha:
        """Cria uma nova figurinha com validações"""
        # Valida campos obrigatórios
        if not numero or not tipo or not posicao:
            raise CampoObrigatorioException("Todos os campos são obrigatórios")

        # Valida tipo e posição
        self._validar_tipo(tipo)
        self._validar_posicao(posicao)

        # Cria e salva
        figurinha = Figurinha(numero=numero, tipo=tipo, posicao=posicao)
        return self.repository.criar(figurinha)

    def obter_figurinha(self, id: int) -> Figurinha:
        """Obtém uma figurinha pelo ID"""
        figurinha = self.repository.obter_por_id(id)
        if not figurinha:
            raise FigurinhaNotFoundException("Figurinha não encontrado")
        return figurinha

    def listar_figurinhas(
        self, tipo: Optional[str] = None, posicao: Optional[str] = None
    ) -> List[Figurinha]:
        """Lista figurinhas com filtros opcionais"""
        if tipo:
            self._validar_tipo(tipo)
            return self.repository.listar_por_tipo(tipo)

        if posicao:
            self._validar_posicao(posicao)
            return self.repository.listar_por_posicao(posicao)

        return self.repository.listar_todas()

    def atualizar_figurinha(
        self, id: int, numero: str, tipo: str, posicao: str
    ) -> Figurinha:
        """Atualiza uma figurinha existente"""
        # Verifica se existe
        figurinha = self.repository.obter_por_id(id)
        if not figurinha:
            raise FigurinhaNotFoundException("Figurinha não encontrado")

        # Valida campos obrigatórios
        if not numero or not tipo or not posicao:
            raise CampoObrigatorioException("Todos os campos são obrigatórios")

        # Valida tipo e posição
        self._validar_tipo(tipo)
        self._validar_posicao(posicao)

        # Atualiza
        figurinha.numero = numero
        figurinha.tipo = tipo
        figurinha.posicao = posicao
        return self.repository.atualizar(figurinha)

    def deletar_figurinha(self, id: int) -> None:
        """Deleta uma figurinha"""
        figurinha = self.repository.obter_por_id(id)
        if not figurinha:
            raise FigurinhaNotFoundException("Figurinha não encontrado")

        self.repository.deletar(id)

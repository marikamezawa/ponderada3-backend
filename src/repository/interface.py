from abc import ABC, abstractmethod
from typing import List, Optional
from src.domain.figurinha import Figurinha


class FiguerinhaRepositoryInterface(ABC):
    """Interface que define o contrato do repositório de figurinhas"""

    @abstractmethod
    def criar(self, figurinha: Figurinha) -> Figurinha:
        """Cria uma nova figurinha"""
        pass

    @abstractmethod
    def obter_por_id(self, id: int) -> Optional[Figurinha]:
        """Obtém uma figurinha pelo ID"""
        pass

    @abstractmethod
    def listar_todas(self) -> List[Figurinha]:
        """Lista todas as figurinhas"""
        pass

    @abstractmethod
    def listar_por_tipo(self, tipo: str) -> List[Figurinha]:
        """Lista figurinhas por tipo"""
        pass

    @abstractmethod
    def listar_por_posicao(self, posicao: str) -> List[Figurinha]:
        """Lista figurinhas por posição"""
        pass

    @abstractmethod
    def atualizar(self, figurinha: Figurinha) -> Figurinha:
        """Atualiza uma figurinha existente"""
        pass

    @abstractmethod
    def deletar(self, id: int) -> bool:
        """Deleta uma figurinha pelo ID"""
        pass

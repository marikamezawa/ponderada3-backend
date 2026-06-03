import sqlite3
from datetime import datetime
from typing import List, Optional
from src.domain.figurinha import Figurinha
from src.repository.interface import FiguerinhaRepositoryInterface


class FiguerinhaRepositorySQLite(FiguerinhaRepositoryInterface):
    """Implementação do repositório usando SQLite"""

    def __init__(self, db_path: str = "figurinhas.db"):
        self.db_path = db_path
        self._init_db()

    def _init_db(self):
        """Inicializa o banco de dados com a tabela"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS figurinhas (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    numero TEXT NOT NULL UNIQUE,
                    tipo TEXT NOT NULL,
                    posicao TEXT NOT NULL,
                    created_at TEXT NOT NULL,
                    updated_at TEXT NOT NULL
                )
            """
            )
            conn.commit()

    def _parse_figurinha(self, row: tuple) -> Figurinha:
        """Converte uma linha do BD em objeto Figurinha"""
        return Figurinha(
            id=row[0],
            numero=row[1],
            tipo=row[2],
            posicao=row[3],
            created_at=datetime.fromisoformat(row[4]),
            updated_at=datetime.fromisoformat(row[5]),
        )

    def criar(self, figurinha: Figurinha) -> Figurinha:
        """Cria uma nova figurinha no banco"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                INSERT INTO figurinhas (numero, tipo, posicao, created_at, updated_at)
                VALUES (?, ?, ?, ?, ?)
            """,
                (
                    figurinha.numero,
                    figurinha.tipo,
                    figurinha.posicao,
                    figurinha.created_at.isoformat(),
                    figurinha.updated_at.isoformat(),
                ),
            )
            conn.commit()
            figurinha.id = cursor.lastrowid
        return figurinha

    def obter_por_id(self, id: int) -> Optional[Figurinha]:
        """Obtém uma figurinha pelo ID"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM figurinhas WHERE id = ?", (id,))
            row = cursor.fetchone()
        return self._parse_figurinha(row) if row else None

    def listar_todas(self) -> List[Figurinha]:
        """Lista todas as figurinhas"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM figurinhas")
            rows = cursor.fetchall()
        return [self._parse_figurinha(row) for row in rows]

    def listar_por_tipo(self, tipo: str) -> List[Figurinha]:
        """Lista figurinhas por tipo"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM figurinhas WHERE tipo = ?", (tipo,))
            rows = cursor.fetchall()
        return [self._parse_figurinha(row) for row in rows]

    def listar_por_posicao(self, posicao: str) -> List[Figurinha]:
        """Lista figurinhas por posição"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM figurinhas WHERE posicao = ?", (posicao,))
            rows = cursor.fetchall()
        return [self._parse_figurinha(row) for row in rows]

    def atualizar(self, figurinha: Figurinha) -> Figurinha:
        """Atualiza uma figurinha existente"""
        figurinha.updated_at = datetime.now()
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                UPDATE figurinhas
                SET numero = ?, tipo = ?, posicao = ?, updated_at = ?
                WHERE id = ?
            """,
                (
                    figurinha.numero,
                    figurinha.tipo,
                    figurinha.posicao,
                    figurinha.updated_at.isoformat(),
                    figurinha.id,
                ),
            )
            conn.commit()
        return figurinha

    def deletar(self, id: int) -> bool:
        """Deleta uma figurinha pelo ID"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM figurinhas WHERE id = ?", (id,))
            conn.commit()
            return cursor.rowcount > 0

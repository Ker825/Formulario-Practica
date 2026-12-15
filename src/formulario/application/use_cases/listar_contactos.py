from __future__ import annotations

from formulario.application.dto.contacto_dto import ContactoDTO, PaginaContactosDTO
from formulario.application.ports.out.contacto_repository import ContactoRepository


class ListarContactos:
    """Use case for cursor-paginated contact listing."""

    def __init__(self, repo: ContactoRepository) -> None:
        self._repo = repo

    def ejecutar(self, cursor: int | None = None, limit: int = 20) -> PaginaContactosDTO:
        limite_acotado = max(1, min(limit, 100))
        entidades, next_cursor, total = self._repo.listar_paginado(cursor, limite_acotado)
        return PaginaContactosDTO(
            items=[ContactoDTO.from_entity(c) for c in entidades],
            next_cursor=next_cursor,
            total=total,
        )

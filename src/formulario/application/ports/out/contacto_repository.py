from __future__ import annotations

from typing import Protocol

from formulario.domain.entities.contacto import Contacto


class ContactoRepository(Protocol):
    """Driven port for persisting and querying contacts."""

    def crear(self, contacto: Contacto) -> Contacto: ...

    def obtener_por_id(self, contacto_id: int) -> Contacto | None: ...

    def listar_paginado(
        self, cursor: int | None, limit: int
    ) -> tuple[list[Contacto], int | None, int]: ...

    def actualizar(self, contacto: Contacto) -> Contacto: ...

    def eliminar(self, contacto_id: int) -> None: ...

from __future__ import annotations

from formulario.application.dto.contacto_dto import ContactoDTO
from formulario.application.ports.out.contacto_repository import ContactoRepository
from formulario.domain.exceptions import ContactoNoEncontrado


class ObtenerContacto:
    """Use case for fetching a single contact by ID."""

    def __init__(self, repo: ContactoRepository) -> None:
        self._repo = repo

    def ejecutar(self, contacto_id: int) -> ContactoDTO:
        contacto = self._repo.obtener_por_id(contacto_id)
        if contacto is None:
            raise ContactoNoEncontrado("No se encontró el contacto solicitado.")
        return ContactoDTO.from_entity(contacto)

from __future__ import annotations

from formulario.application.ports.out.contacto_repository import ContactoRepository
from formulario.domain.exceptions import ContactoNoEncontrado


class EliminarContacto:
    """Use case for deleting an existing contact."""

    def __init__(self, repo: ContactoRepository) -> None:
        self._repo = repo

    def ejecutar(self, contacto_id: int) -> None:
        contacto = self._repo.obtener_por_id(contacto_id)
        if contacto is None:
            raise ContactoNoEncontrado("No se encontró el contacto solicitado.")
        self._repo.eliminar(contacto_id)

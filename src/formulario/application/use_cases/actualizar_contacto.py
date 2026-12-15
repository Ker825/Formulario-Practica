from __future__ import annotations

from formulario.application.dto.contacto_dto import ActualizarContactoCommand, ContactoDTO
from formulario.application.ports.out.contacto_repository import ContactoRepository
from formulario.domain.exceptions import ContactoNoEncontrado


class ActualizarContacto:
    """Use case for updating an existing contact."""

    def __init__(self, repo: ContactoRepository) -> None:
        self._repo = repo

    def ejecutar(self, command: ActualizarContactoCommand) -> ContactoDTO:
        contacto = self._repo.obtener_por_id(command.id)
        if contacto is None:
            raise ContactoNoEncontrado("No se encontró el contacto solicitado.")
        contacto.actualizar(
            nombre=command.nombre,
            email=command.email,
            sexo=command.sexo,
            intereses=command.intereses,
            telefono=command.telefono,
            mensaje=command.mensaje,
        )
        actualizado = self._repo.actualizar(contacto)
        return ContactoDTO.from_entity(actualizado)

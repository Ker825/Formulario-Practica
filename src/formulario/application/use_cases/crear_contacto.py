from __future__ import annotations

from formulario.application.dto.contacto_dto import ContactoDTO, CrearContactoCommand
from formulario.application.ports.out.contacto_repository import ContactoRepository
from formulario.domain.entities.contacto import Contacto


class CrearContacto:
    """Use case for creating and persisting a new contact."""

    def __init__(self, repo: ContactoRepository) -> None:
        self._repo = repo

    def ejecutar(self, command: CrearContactoCommand) -> ContactoDTO:
        contacto = Contacto.crear(
            nombre=command.nombre,
            email=command.email,
            sexo=command.sexo,
            intereses=command.intereses,
            telefono=command.telefono,
            mensaje=command.mensaje,
        )
        guardado = self._repo.crear(contacto)
        return ContactoDTO.from_entity(guardado)

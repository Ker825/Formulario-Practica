from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime

from formulario.domain.entities.contacto import Contacto


@dataclass(frozen=True, slots=True)
class CrearContactoCommand:
    """Input command for creating a new contact."""

    nombre: str
    email: str | None = None
    sexo: str | None = None
    intereses: str | None = None
    telefono: str | None = None
    mensaje: str | None = None


@dataclass(frozen=True, slots=True)
class ActualizarContactoCommand:
    """Input command for updating an existing contact."""

    id: int
    nombre: str
    email: str | None = None
    sexo: str | None = None
    intereses: str | None = None
    telefono: str | None = None
    mensaje: str | None = None


@dataclass(frozen=True, slots=True)
class ContactoDTO:
    """Output DTO representing a persisted contact."""

    id: int
    nombre: str
    email: str | None
    sexo: str | None
    intereses: str | None
    telefono: str | None
    mensaje: str | None
    created_at: datetime

    @classmethod
    def from_entity(cls, contacto: Contacto) -> ContactoDTO:
        if contacto.id is None:
            raise ValueError("El contacto persistido debe tener un identificador.")
        return cls(
            id=contacto.id,
            nombre=contacto.nombre.valor,
            email=contacto.email.valor if contacto.email else None,
            sexo=contacto.sexo.value if contacto.sexo else None,
            intereses=contacto.intereses.value if contacto.intereses else None,
            telefono=contacto.telefono.valor if contacto.telefono else None,
            mensaje=contacto.mensaje.valor if contacto.mensaje else None,
            created_at=contacto.created_at,
        )


@dataclass(frozen=True, slots=True)
class PaginaContactosDTO:
    """Cursor-paginated list of contacts."""

    items: list[ContactoDTO]
    next_cursor: int | None
    total: int

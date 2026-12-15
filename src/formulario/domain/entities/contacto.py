from __future__ import annotations

from dataclasses import dataclass, field
from datetime import UTC, datetime

from formulario.domain.value_objects.email import Email
from formulario.domain.value_objects.interes import Interes
from formulario.domain.value_objects.mensaje import Mensaje
from formulario.domain.value_objects.nombre import Nombre
from formulario.domain.value_objects.sexo import Sexo
from formulario.domain.value_objects.telefono import Telefono


def _limpiar_opcional(raw: str | None) -> str | None:
    if raw is None:
        return None
    limpio = raw.strip()
    return limpio if limpio else None


@dataclass(slots=True)
class Contacto:
    """Contact Aggregate Root encapsulating validation invariants."""

    nombre: Nombre
    email: Email | None = None
    sexo: Sexo | None = None
    intereses: Interes | None = None
    telefono: Telefono | None = None
    mensaje: Mensaje | None = None
    id: int | None = None
    created_at: datetime = field(default_factory=lambda: datetime.now(UTC))

    @classmethod
    def crear(
        cls,
        *,
        nombre: str,
        email: str | None = None,
        sexo: str | None = None,
        intereses: str | None = None,
        telefono: str | None = None,
        mensaje: str | None = None,
        id: int | None = None,
        created_at: datetime | None = None,
    ) -> Contacto:
        email_limpio = _limpiar_opcional(email)
        tel_limpio = _limpiar_opcional(telefono)
        msg_limpio = _limpiar_opcional(mensaje)

        return cls(
            id=id,
            nombre=Nombre.crear(nombre),
            email=Email.crear(email_limpio) if email_limpio is not None else None,
            sexo=Sexo.from_raw(sexo),
            intereses=Interes.from_raw(intereses),
            telefono=Telefono.crear(tel_limpio) if tel_limpio is not None else None,
            mensaje=Mensaje.crear(msg_limpio) if msg_limpio is not None else None,
            created_at=created_at or datetime.now(UTC),
        )

    def actualizar(
        self,
        *,
        nombre: str,
        email: str | None = None,
        sexo: str | None = None,
        intereses: str | None = None,
        telefono: str | None = None,
        mensaje: str | None = None,
    ) -> None:
        email_limpio = _limpiar_opcional(email)
        tel_limpio = _limpiar_opcional(telefono)
        msg_limpio = _limpiar_opcional(mensaje)

        self.nombre = Nombre.crear(nombre)
        self.email = Email.crear(email_limpio) if email_limpio is not None else None
        self.sexo = Sexo.from_raw(sexo)
        self.intereses = Interes.from_raw(intereses)
        self.telefono = Telefono.crear(tel_limpio) if tel_limpio is not None else None
        self.mensaje = Mensaje.crear(msg_limpio) if msg_limpio is not None else None

from __future__ import annotations

import re
from dataclasses import dataclass

from formulario.domain.exceptions import DatosContactoInvalidos

_EMAIL_REGEX = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


@dataclass(frozen=True, slots=True)
class Email:
    """Validated, lowercase-normalized email address."""

    valor: str

    def __post_init__(self) -> None:
        limpio = self.valor.strip().lower()
        if not limpio or len(limpio) > 254 or not _EMAIL_REGEX.match(limpio):
            raise DatosContactoInvalidos(
                "El correo electrónico no tiene un formato válido.",
                campo="email",
            )
        object.__setattr__(self, "valor", limpio)

    @classmethod
    def crear(cls, valor: str) -> Email:
        return cls(valor)

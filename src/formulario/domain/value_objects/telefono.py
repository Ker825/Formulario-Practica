from __future__ import annotations

import re
from dataclasses import dataclass

from formulario.domain.exceptions import DatosContactoInvalidos

_TELEFONO_REGEX = re.compile(r"^\d{10}$")


@dataclass(frozen=True, slots=True)
class Telefono:
    """Validated 10-digit ASCII phone number."""

    valor: str

    def __post_init__(self) -> None:
        limpio = self.valor.strip()
        if not _TELEFONO_REGEX.match(limpio):
            raise DatosContactoInvalidos(
                "El teléfono debe tener exactamente 10 dígitos numéricos.",
                campo="telefono",
            )
        object.__setattr__(self, "valor", limpio)

    @classmethod
    def crear(cls, valor: str) -> Telefono:
        return cls(valor)

from __future__ import annotations

from dataclasses import dataclass

from formulario.domain.exceptions import DatosContactoInvalidos


@dataclass(frozen=True, slots=True)
class Mensaje:
    """Validated optional message up to 1000 characters."""

    valor: str

    def __post_init__(self) -> None:
        limpio = self.valor.strip()
        if len(limpio) > 1000:
            raise DatosContactoInvalidos(
                "El mensaje no puede superar los 1000 caracteres.",
                campo="mensaje",
            )
        object.__setattr__(self, "valor", limpio)

    @classmethod
    def crear(cls, valor: str) -> Mensaje:
        return cls(valor)

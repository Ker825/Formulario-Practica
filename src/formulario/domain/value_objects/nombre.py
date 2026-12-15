from __future__ import annotations

from dataclasses import dataclass

from formulario.domain.exceptions import DatosContactoInvalidos


@dataclass(frozen=True, slots=True)
class Nombre:
    """Validated contact name (1..100 chars after stripping)."""

    valor: str

    def __post_init__(self) -> None:
        limpio = self.valor.strip()
        if not limpio:
            raise DatosContactoInvalidos("El nombre es obligatorio.", campo="nombre")
        if len(limpio) > 100:
            raise DatosContactoInvalidos(
                "El nombre no puede superar los 100 caracteres.",
                campo="nombre",
            )
        object.__setattr__(self, "valor", limpio)

    @classmethod
    def crear(cls, valor: str) -> Nombre:
        return cls(valor)

from __future__ import annotations

from enum import StrEnum

from formulario.domain.exceptions import DatosContactoInvalidos


class Sexo(StrEnum):
    """Canonical gender values normalizing legacy PHP inconsistencies."""

    HOMBRE = "Hombre"
    MUJER = "Mujer"
    NO_ESPECIFICADO = "No especificado"

    @classmethod
    def from_raw(cls, raw: str | None) -> Sexo | None:
        if raw is None:
            return None
        limpio = raw.strip()
        if not limpio:
            return None
        normalizado = _SEXO_ALIASES.get(limpio.lower())
        if normalizado is None:
            raise DatosContactoInvalidos(
                "La opción de sexo seleccionada no es válida.",
                campo="sexo",
            )
        return normalizado


_SEXO_ALIASES: dict[str, Sexo] = {
    "hombre": Sexo.HOMBRE,
    "mujer": Sexo.MUJER,
    "noespecificado": Sexo.NO_ESPECIFICADO,
    "no especificado": Sexo.NO_ESPECIFICADO,
    "no_especificado": Sexo.NO_ESPECIFICADO,
}

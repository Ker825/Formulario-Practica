from __future__ import annotations

from enum import StrEnum

from formulario.domain.exceptions import DatosContactoInvalidos


class Interes(StrEnum):
    """Canonical interest categories normalizing accented/unaccented inputs."""

    TECNOLOGIA = "Tecnología"
    PROGRAMACION = "Programación"
    DISENO_WEB = "Diseño Web"
    EDUCACION = "Educación"
    OTRO = "Otro"

    @classmethod
    def from_raw(cls, raw: str | None) -> Interes | None:
        if raw is None:
            return None
        limpio = raw.strip()
        if not limpio:
            return None
        normalizado = _INTERES_ALIASES.get(limpio.lower())
        if normalizado is None:
            raise DatosContactoInvalidos(
                "El interés seleccionado no es válido.",
                campo="intereses",
            )
        return normalizado


_INTERES_ALIASES: dict[str, Interes] = {
    "tecnologia": Interes.TECNOLOGIA,
    "tecnología": Interes.TECNOLOGIA,
    "programacion": Interes.PROGRAMACION,
    "programación": Interes.PROGRAMACION,
    "diseno web": Interes.DISENO_WEB,
    "diseño web": Interes.DISENO_WEB,
    "educacion": Interes.EDUCACION,
    "educación": Interes.EDUCACION,
    "otro": Interes.OTRO,
}

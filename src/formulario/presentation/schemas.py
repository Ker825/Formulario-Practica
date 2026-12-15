from __future__ import annotations

from dataclasses import dataclass

from pydantic import BaseModel, Field

from formulario.domain.value_objects.interes import Interes
from formulario.domain.value_objects.sexo import Sexo

OPCIONES_SEXO: list[str] = [s.value for s in Sexo]
OPCIONES_INTERES: list[str] = [i.value for i in Interes]


class ContactoFormInput(BaseModel):
    """Boundary schema parsing raw HTML form fields once at entry."""

    nombre: str = Field(default="")
    email: str | None = Field(default=None)
    sexo: str | None = Field(default=None)
    intereses: str | None = Field(default=None)
    telefono: str | None = Field(default=None)
    mensaje: str | None = Field(default=None)


@dataclass(frozen=True, slots=True)
class FormValores:
    """Preserved form values for re-rendering on validation errors."""

    nombre: str = ""
    email: str = ""
    sexo: str = ""
    intereses: str = ""
    telefono: str = ""
    mensaje: str = ""

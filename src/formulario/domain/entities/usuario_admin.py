from __future__ import annotations

from dataclasses import dataclass

from formulario.domain.exceptions import DatosContactoInvalidos


@dataclass(slots=True)
class UsuarioAdmin:
    """Administrator entity with lowercase-normalized login."""

    login: str
    password_hash: str
    id: int | None = None

    @classmethod
    def crear(cls, *, login: str, password_hash: str, id: int | None = None) -> UsuarioAdmin:
        limpio = login.strip().lower()
        if not limpio or len(limpio) > 64:
            raise DatosContactoInvalidos(
                "El nombre de usuario debe tener entre 1 y 64 caracteres.",
                campo="usuario",
            )
        if not password_hash:
            raise DatosContactoInvalidos(
                "El hash de contraseña no puede estar vacío.",
                campo="password",
            )
        return cls(id=id, login=limpio, password_hash=password_hash)

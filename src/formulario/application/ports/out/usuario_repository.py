from __future__ import annotations

from typing import Protocol

from formulario.domain.entities.usuario_admin import UsuarioAdmin


class UsuarioRepository(Protocol):
    """Driven port for administrator account persistence."""

    def obtener_por_login(self, login: str) -> UsuarioAdmin | None: ...

    def guardar(self, usuario: UsuarioAdmin) -> UsuarioAdmin: ...

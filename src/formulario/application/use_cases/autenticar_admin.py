from __future__ import annotations

from formulario.application.ports.out.password_hasher import PasswordHasher
from formulario.application.ports.out.usuario_repository import UsuarioRepository
from formulario.domain.entities.usuario_admin import UsuarioAdmin
from formulario.domain.exceptions import CredencialesInvalidas


class AutenticarAdmin:
    """Use case for verifying administrator credentials."""

    def __init__(self, repo: UsuarioRepository, hasher: PasswordHasher) -> None:
        self._repo = repo
        self._hasher = hasher

    def ejecutar(self, login: str, password: str) -> UsuarioAdmin:
        login_limpio = login.strip().lower()
        if not login_limpio or not password:
            raise CredencialesInvalidas("Usuario o contraseña incorrectos.")

        usuario = self._repo.obtener_por_login(login_limpio)
        if usuario is None or not self._hasher.verify(password, usuario.password_hash):
            raise CredencialesInvalidas("Usuario o contraseña incorrectos.")
        return usuario

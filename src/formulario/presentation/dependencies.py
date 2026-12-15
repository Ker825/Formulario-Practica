from __future__ import annotations

from dataclasses import dataclass

from fastapi import Request, Response
from fastapi.templating import Jinja2Templates

from formulario.application.use_cases.actualizar_contacto import ActualizarContacto
from formulario.application.use_cases.autenticar_admin import AutenticarAdmin
from formulario.application.use_cases.crear_contacto import CrearContacto
from formulario.application.use_cases.eliminar_contacto import EliminarContacto
from formulario.application.use_cases.listar_contactos import ListarContactos
from formulario.application.use_cases.obtener_contacto import ObtenerContacto
from formulario.infrastructure.security.session import SessionManager

SESSION_COOKIE_NAME = "formulario_session"
CSRF_COOKIE_NAME = "formulario_csrf"


@dataclass(slots=True)
class AppContainer:
    """Presentation-visible container wired in the Composition Root."""

    templates: Jinja2Templates
    session_manager: SessionManager
    cookie_secure: bool
    crear_contacto: CrearContacto
    listar_contactos: ListarContactos
    obtener_contacto: ObtenerContacto
    actualizar_contacto: ActualizarContacto
    eliminar_contacto: EliminarContacto
    autenticar_admin: AutenticarAdmin


def get_container(request: Request) -> AppContainer:
    container: AppContainer = request.app.state.container
    return container


def get_current_admin(request: Request) -> str | None:
    container = get_container(request)
    token = request.cookies.get(SESSION_COOKIE_NAME)
    return container.session_manager.leer_session_token(token)


def ensure_csrf_token(request: Request, scope: str) -> tuple[str, bool]:
    """Return (token, should_set_cookie) reusing a valid cookie for the scope."""
    container = get_container(request)
    existing = request.cookies.get(CSRF_COOKIE_NAME)
    if container.session_manager.verificar_csrf_token(existing, existing, scope=scope) and existing:
        return existing, False
    return container.session_manager.crear_csrf_token(scope=scope), True


def set_csrf_cookie(response: Response, token: str, secure: bool) -> None:
    response.set_cookie(
        key=CSRF_COOKIE_NAME,
        value=token,
        httponly=True,
        samesite="lax",
        secure=secure,
        path="/",
    )


def verify_csrf(request: Request, form_token: str | None, scope: str) -> bool:
    container = get_container(request)
    cookie_token = request.cookies.get(CSRF_COOKIE_NAME)
    return container.session_manager.verificar_csrf_token(
        cookie_token=cookie_token,
        form_token=form_token,
        scope=scope,
    )

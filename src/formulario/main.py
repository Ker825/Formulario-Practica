from __future__ import annotations

from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from pathlib import Path

import uvicorn
from fastapi import FastAPI, Request, status
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from formulario.application.use_cases.actualizar_contacto import ActualizarContacto
from formulario.application.use_cases.autenticar_admin import AutenticarAdmin
from formulario.application.use_cases.crear_contacto import CrearContacto
from formulario.application.use_cases.eliminar_contacto import EliminarContacto
from formulario.application.use_cases.listar_contactos import ListarContactos
from formulario.application.use_cases.obtener_contacto import ObtenerContacto
from formulario.infrastructure.config import Settings
from formulario.infrastructure.persistence.database import crear_engine, crear_session_factory
from formulario.infrastructure.persistence.repositories import (
    SqlAlchemyContactoRepository,
    SqlAlchemyUsuarioRepository,
)
from formulario.infrastructure.security.password_hasher import Argon2PasswordHasher
from formulario.infrastructure.security.session import SessionManager
from formulario.presentation.dependencies import AppContainer
from formulario.presentation.routers import admin, auth, public

PRESENTATION_DIR = Path(__file__).resolve().parent / "presentation"


def create_app(settings: Settings | None = None) -> FastAPI:
    """Composition Root wiring domain, application, infrastructure, and presentation."""
    cfg = settings or Settings()
    engine = crear_engine(cfg.database_url)
    session_factory = crear_session_factory(engine)

    contacto_repo = SqlAlchemyContactoRepository(session_factory)
    usuario_repo = SqlAlchemyUsuarioRepository(session_factory)
    password_hasher = Argon2PasswordHasher()
    session_manager = SessionManager(secret_key=cfg.secret_key)

    templates = Jinja2Templates(directory=PRESENTATION_DIR / "templates")
    container = AppContainer(
        templates=templates,
        session_manager=session_manager,
        cookie_secure=cfg.cookie_secure,
        crear_contacto=CrearContacto(contacto_repo),
        listar_contactos=ListarContactos(contacto_repo),
        obtener_contacto=ObtenerContacto(contacto_repo),
        actualizar_contacto=ActualizarContacto(contacto_repo),
        eliminar_contacto=EliminarContacto(contacto_repo),
        autenticar_admin=AutenticarAdmin(usuario_repo, password_hasher),
    )

    @asynccontextmanager
    async def lifespan(_app: FastAPI) -> AsyncIterator[None]:
        try:
            yield
        finally:
            engine.dispose()

    application = FastAPI(
        title="Formulario de Contactos",
        version="1.0.0",
        lifespan=lifespan,
    )
    application.state.container = container

    @application.exception_handler(Exception)
    async def unhandled_exception_handler(request: Request, _exc: Exception) -> HTMLResponse:
        return templates.TemplateResponse(
            request=request,
            name="error.html",
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            context={
                "admin_usuario": None,
                "titulo": "Error interno",
                "mensaje": "Ocurrió un error inesperado al procesar tu solicitud.",
                "volver_url": "/",
                "volver_texto": "Volver al inicio",
            },
        )

    application.mount(
        "/static",
        StaticFiles(directory=PRESENTATION_DIR / "static"),
        name="static",
    )
    application.include_router(public.router)
    application.include_router(auth.router)
    application.include_router(admin.router)

    return application


app = create_app()


def run() -> None:
    """CLI entrypoint to launch the development server."""
    uvicorn.run("formulario.main:app", host="127.0.0.1", port=8000, reload=True)

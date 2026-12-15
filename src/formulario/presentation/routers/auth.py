from __future__ import annotations

from fastapi import APIRouter, Form, Request, Response, status
from fastapi.responses import HTMLResponse, RedirectResponse

from formulario.domain.exceptions import CredencialesInvalidas
from formulario.presentation.dependencies import (
    CSRF_COOKIE_NAME,
    SESSION_COOKIE_NAME,
    ensure_csrf_token,
    get_container,
    get_current_admin,
    set_csrf_cookie,
    verify_csrf,
)

router = APIRouter(tags=["Autenticación"])


@router.get("/login", response_class=HTMLResponse)
def mostrar_login(request: Request) -> Response:
    container = get_container(request)
    admin_usuario = get_current_admin(request)
    if admin_usuario is not None:
        return RedirectResponse(url="/admin/contactos", status_code=status.HTTP_303_SEE_OTHER)

    csrf_token, debe_setear = ensure_csrf_token(request, scope="anon")
    response = container.templates.TemplateResponse(
        request=request,
        name="login.html",
        context={
            "admin_usuario": None,
            "csrf_token": csrf_token,
            "usuario_previo": "",
            "error_mensaje": None,
        },
    )
    if debe_setear:
        set_csrf_cookie(response, csrf_token, container.cookie_secure)
    return response


@router.post("/login", response_class=HTMLResponse)
def procesar_login(
    request: Request,
    csrf_token: str | None = Form(default=None),
    usuario: str = Form(default=""),
    password: str = Form(default=""),
) -> Response:
    container = get_container(request)

    if not verify_csrf(request, csrf_token, scope="anon"):
        return container.templates.TemplateResponse(
            request=request,
            name="error.html",
            status_code=status.HTTP_403_FORBIDDEN,
            context={
                "admin_usuario": None,
                "titulo": "Solicitud rechazada",
                "mensaje": (
                    "El token de seguridad no es válido. Recarga la página e intenta de nuevo."
                ),
                "volver_url": "/login",
                "volver_texto": "Volver al inicio de sesión",
            },
        )

    try:
        admin = container.autenticar_admin.ejecutar(login=usuario, password=password)
    except CredencialesInvalidas as exc:
        nuevo_csrf, debe_setear = ensure_csrf_token(request, scope="anon")
        response = container.templates.TemplateResponse(
            request=request,
            name="login.html",
            status_code=status.HTTP_401_UNAUTHORIZED,
            context={
                "admin_usuario": None,
                "csrf_token": nuevo_csrf,
                "usuario_previo": usuario.strip(),
                "error_mensaje": str(exc),
            },
        )
        if debe_setear:
            set_csrf_cookie(response, nuevo_csrf, container.cookie_secure)
        return response

    session_token = container.session_manager.crear_session_token(admin.login)
    admin_csrf = container.session_manager.crear_csrf_token(scope=admin.login)
    redirect = RedirectResponse(url="/admin/contactos", status_code=status.HTTP_303_SEE_OTHER)
    redirect.set_cookie(
        key=SESSION_COOKIE_NAME,
        value=session_token,
        httponly=True,
        samesite="lax",
        secure=container.cookie_secure,
        max_age=86400,
        path="/",
    )
    set_csrf_cookie(redirect, admin_csrf, container.cookie_secure)
    return redirect


@router.post("/logout")
def cerrar_sesion(
    request: Request,
    csrf_token: str | None = Form(default=None),
) -> Response:
    container = get_container(request)
    admin_usuario = get_current_admin(request)
    if admin_usuario is None:
        return RedirectResponse(url="/login", status_code=status.HTTP_303_SEE_OTHER)

    if not verify_csrf(request, csrf_token, scope=admin_usuario):
        return container.templates.TemplateResponse(
            request=request,
            name="error.html",
            status_code=status.HTTP_403_FORBIDDEN,
            context={
                "admin_usuario": admin_usuario,
                "titulo": "Solicitud rechazada",
                "mensaje": "Token de seguridad inválido al cerrar sesión.",
                "volver_url": "/admin/contactos",
                "volver_texto": "Volver al panel",
            },
        )

    redirect = RedirectResponse(url="/login", status_code=status.HTTP_303_SEE_OTHER)
    redirect.delete_cookie(key=SESSION_COOKIE_NAME, path="/")
    redirect.delete_cookie(key=CSRF_COOKIE_NAME, path="/")
    return redirect

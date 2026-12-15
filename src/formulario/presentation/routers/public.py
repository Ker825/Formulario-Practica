from __future__ import annotations

from fastapi import APIRouter, Form, Request, status
from fastapi.responses import HTMLResponse

from formulario.application.dto.contacto_dto import CrearContactoCommand
from formulario.domain.exceptions import DatosContactoInvalidos
from formulario.presentation.dependencies import (
    ensure_csrf_token,
    get_container,
    get_current_admin,
    set_csrf_cookie,
    verify_csrf,
)
from formulario.presentation.schemas import (
    OPCIONES_INTERES,
    OPCIONES_SEXO,
    ContactoFormInput,
    FormValores,
)

router = APIRouter(tags=["Público"])


@router.get("/", response_class=HTMLResponse)
def mostrar_formulario(request: Request) -> HTMLResponse:
    container = get_container(request)
    admin_usuario = get_current_admin(request)
    scope = admin_usuario or "anon"
    csrf_token, debe_setear = ensure_csrf_token(request, scope=scope)

    response = container.templates.TemplateResponse(
        request=request,
        name="formulario.html",
        context={
            "admin_usuario": admin_usuario,
            "csrf_token": csrf_token,
            "opciones_sexo": OPCIONES_SEXO,
            "opciones_interes": OPCIONES_INTERES,
            "valores": FormValores(),
            "error_mensaje": None,
        },
    )
    if debe_setear:
        set_csrf_cookie(response, csrf_token, container.cookie_secure)
    return response


@router.post("/contactos", response_class=HTMLResponse)
def registrar_contacto(
    request: Request,
    csrf_token: str | None = Form(default=None),
    nombre: str = Form(default=""),
    email: str | None = Form(default=None),
    sexo: str | None = Form(default=None),
    intereses: str | None = Form(default=None),
    telefono: str | None = Form(default=None),
    mensaje: str | None = Form(default=None),
) -> HTMLResponse:
    container = get_container(request)
    admin_usuario = get_current_admin(request)
    scope = admin_usuario or "anon"

    if not verify_csrf(request, csrf_token, scope=scope):
        return container.templates.TemplateResponse(
            request=request,
            name="error.html",
            status_code=status.HTTP_403_FORBIDDEN,
            context={
                "admin_usuario": admin_usuario,
                "titulo": "Solicitud rechazada",
                "mensaje": "El token de seguridad expiró o no es válido. Recarga el formulario.",
                "volver_url": "/",
                "volver_texto": "Volver al formulario",
            },
        )

    parsed = ContactoFormInput(
        nombre=nombre,
        email=email,
        sexo=sexo,
        intereses=intereses,
        telefono=telefono,
        mensaje=mensaje,
    )
    valores_previos = FormValores(
        nombre=parsed.nombre,
        email=parsed.email or "",
        sexo=parsed.sexo or "",
        intereses=parsed.intereses or "",
        telefono=parsed.telefono or "",
        mensaje=parsed.mensaje or "",
    )

    try:
        contacto_dto = container.crear_contacto.ejecutar(
            CrearContactoCommand(
                nombre=parsed.nombre,
                email=parsed.email,
                sexo=parsed.sexo,
                intereses=parsed.intereses,
                telefono=parsed.telefono,
                mensaje=parsed.mensaje,
            )
        )
    except DatosContactoInvalidos as exc:
        nuevo_csrf, debe_setear = ensure_csrf_token(request, scope=scope)
        response = container.templates.TemplateResponse(
            request=request,
            name="formulario.html",
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            context={
                "admin_usuario": admin_usuario,
                "csrf_token": nuevo_csrf,
                "opciones_sexo": OPCIONES_SEXO,
                "opciones_interes": OPCIONES_INTERES,
                "valores": valores_previos,
                "error_mensaje": exc.mensaje,
            },
        )
        if debe_setear:
            set_csrf_cookie(response, nuevo_csrf, container.cookie_secure)
        return response

    return container.templates.TemplateResponse(
        request=request,
        name="confirmacion.html",
        status_code=status.HTTP_201_CREATED,
        context={
            "admin_usuario": admin_usuario,
            "contacto": contacto_dto,
        },
    )

from __future__ import annotations

from fastapi import APIRouter, Form, Path, Query, Request, Response, status
from fastapi.responses import HTMLResponse, RedirectResponse

from formulario.application.dto.contacto_dto import ActualizarContactoCommand
from formulario.domain.exceptions import ContactoNoEncontrado, DatosContactoInvalidos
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

router = APIRouter(prefix="/admin/contactos", tags=["Administración"])


def _redirigir_login() -> RedirectResponse:
    return RedirectResponse(url="/login", status_code=status.HTTP_303_SEE_OTHER)


def _error_no_encontrado(request: Request, admin_usuario: str) -> HTMLResponse:
    container = get_container(request)
    return container.templates.TemplateResponse(
        request=request,
        name="error.html",
        status_code=status.HTTP_404_NOT_FOUND,
        context={
            "admin_usuario": admin_usuario,
            "titulo": "Contacto no encontrado",
            "mensaje": "El registro solicitado no existe o ya fue eliminado.",
            "volver_url": "/admin/contactos",
            "volver_texto": "Volver a la lista",
        },
    )


def _error_csrf(request: Request, admin_usuario: str) -> HTMLResponse:
    container = get_container(request)
    return container.templates.TemplateResponse(
        request=request,
        name="error.html",
        status_code=status.HTTP_403_FORBIDDEN,
        context={
            "admin_usuario": admin_usuario,
            "titulo": "Solicitud rechazada",
            "mensaje": "El token de seguridad no es válido o expiró.",
            "volver_url": "/admin/contactos",
            "volver_texto": "Volver a la lista",
        },
    )


_EXITO_MENSAJES: dict[str, str] = {
    "updated": "Los cambios del contacto se guardaron correctamente.",
    "deleted": "El contacto se eliminó correctamente.",
}


@router.get("", response_class=HTMLResponse)
def listar_contactos(
    request: Request,
    cursor: int | None = Query(default=None, ge=1),
    limit: int = Query(default=20, ge=1, le=100),
    ok: str | None = Query(default=None),
) -> Response:
    admin_usuario = get_current_admin(request)
    if admin_usuario is None:
        return _redirigir_login()

    container = get_container(request)
    pagina = container.listar_contactos.ejecutar(cursor=cursor, limit=limit)
    csrf_token, debe_setear = ensure_csrf_token(request, scope=admin_usuario)
    exito_mensaje = _EXITO_MENSAJES.get(ok) if ok is not None else None

    response = container.templates.TemplateResponse(
        request=request,
        name="admin/lista.html",
        context={
            "admin_usuario": admin_usuario,
            "csrf_token": csrf_token,
            "pagina": pagina,
            "tiene_cursor": cursor is not None,
            "exito_mensaje": exito_mensaje,
        },
    )
    if debe_setear:
        set_csrf_cookie(response, csrf_token, container.cookie_secure)
    return response


@router.get("/{contacto_id}/editar", response_class=HTMLResponse)
def mostrar_editar(
    request: Request,
    contacto_id: int = Path(..., ge=1),
) -> Response:
    admin_usuario = get_current_admin(request)
    if admin_usuario is None:
        return _redirigir_login()

    container = get_container(request)
    try:
        contacto = container.obtener_contacto.ejecutar(contacto_id)
    except ContactoNoEncontrado:
        return _error_no_encontrado(request, admin_usuario)

    csrf_token, debe_setear = ensure_csrf_token(request, scope=admin_usuario)
    valores = FormValores(
        nombre=contacto.nombre,
        email=contacto.email or "",
        sexo=contacto.sexo or "",
        intereses=contacto.intereses or "",
        telefono=contacto.telefono or "",
        mensaje=contacto.mensaje or "",
    )
    response = container.templates.TemplateResponse(
        request=request,
        name="admin/editar.html",
        context={
            "admin_usuario": admin_usuario,
            "csrf_token": csrf_token,
            "contacto": contacto,
            "valores": valores,
            "opciones_sexo": OPCIONES_SEXO,
            "opciones_interes": OPCIONES_INTERES,
            "error_mensaje": None,
        },
    )
    if debe_setear:
        set_csrf_cookie(response, csrf_token, container.cookie_secure)
    return response


@router.post("/{contacto_id}/editar", response_class=HTMLResponse)
def guardar_edicion(
    request: Request,
    contacto_id: int = Path(..., ge=1),
    csrf_token: str | None = Form(default=None),
    nombre: str = Form(default=""),
    email: str | None = Form(default=None),
    sexo: str | None = Form(default=None),
    intereses: str | None = Form(default=None),
    telefono: str | None = Form(default=None),
    mensaje: str | None = Form(default=None),
) -> Response:
    admin_usuario = get_current_admin(request)
    if admin_usuario is None:
        return _redirigir_login()

    if not verify_csrf(request, csrf_token, scope=admin_usuario):
        return _error_csrf(request, admin_usuario)

    container = get_container(request)
    parsed = ContactoFormInput(
        nombre=nombre,
        email=email,
        sexo=sexo,
        intereses=intereses,
        telefono=telefono,
        mensaje=mensaje,
    )
    valores = FormValores(
        nombre=parsed.nombre,
        email=parsed.email or "",
        sexo=parsed.sexo or "",
        intereses=parsed.intereses or "",
        telefono=parsed.telefono or "",
        mensaje=parsed.mensaje or "",
    )

    try:
        container.actualizar_contacto.ejecutar(
            ActualizarContactoCommand(
                id=contacto_id,
                nombre=parsed.nombre,
                email=parsed.email,
                sexo=parsed.sexo,
                intereses=parsed.intereses,
                telefono=parsed.telefono,
                mensaje=parsed.mensaje,
            )
        )
    except ContactoNoEncontrado:
        return _error_no_encontrado(request, admin_usuario)
    except DatosContactoInvalidos as exc:
        contacto_actual = container.obtener_contacto.ejecutar(contacto_id)
        nuevo_csrf, debe_setear = ensure_csrf_token(request, scope=admin_usuario)
        response = container.templates.TemplateResponse(
            request=request,
            name="admin/editar.html",
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            context={
                "admin_usuario": admin_usuario,
                "csrf_token": nuevo_csrf,
                "contacto": contacto_actual,
                "valores": valores,
                "opciones_sexo": OPCIONES_SEXO,
                "opciones_interes": OPCIONES_INTERES,
                "error_mensaje": exc.mensaje,
            },
        )
        if debe_setear:
            set_csrf_cookie(response, nuevo_csrf, container.cookie_secure)
        return response

    return RedirectResponse(
        url="/admin/contactos?ok=updated",
        status_code=status.HTTP_303_SEE_OTHER,
    )


@router.get("/{contacto_id}/eliminar", response_class=HTMLResponse)
def confirmar_eliminacion(
    request: Request,
    contacto_id: int = Path(..., ge=1),
) -> Response:
    admin_usuario = get_current_admin(request)
    if admin_usuario is None:
        return _redirigir_login()

    container = get_container(request)
    try:
        contacto = container.obtener_contacto.ejecutar(contacto_id)
    except ContactoNoEncontrado:
        return _error_no_encontrado(request, admin_usuario)

    csrf_token, debe_setear = ensure_csrf_token(request, scope=admin_usuario)
    response = container.templates.TemplateResponse(
        request=request,
        name="admin/eliminar.html",
        context={
            "admin_usuario": admin_usuario,
            "csrf_token": csrf_token,
            "contacto": contacto,
        },
    )
    if debe_setear:
        set_csrf_cookie(response, csrf_token, container.cookie_secure)
    return response


@router.post("/{contacto_id}/eliminar", response_class=HTMLResponse)
def ejecutar_eliminacion(
    request: Request,
    contacto_id: int = Path(..., ge=1),
    csrf_token: str | None = Form(default=None),
) -> Response:
    admin_usuario = get_current_admin(request)
    if admin_usuario is None:
        return _redirigir_login()

    if not verify_csrf(request, csrf_token, scope=admin_usuario):
        return _error_csrf(request, admin_usuario)

    container = get_container(request)
    try:
        container.eliminar_contacto.ejecutar(contacto_id)
    except ContactoNoEncontrado:
        return _error_no_encontrado(request, admin_usuario)

    return RedirectResponse(
        url="/admin/contactos?ok=deleted",
        status_code=status.HTTP_303_SEE_OTHER,
    )

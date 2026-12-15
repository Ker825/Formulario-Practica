from __future__ import annotations

from datetime import UTC

from formulario.domain.entities.contacto import Contacto
from formulario.domain.entities.usuario_admin import UsuarioAdmin
from formulario.infrastructure.persistence.models import ContactoORM, UsuarioORM


def contacto_to_domain(row: ContactoORM) -> Contacto:
    """Translate ORM row into a domain Contacto entity."""
    created_at = row.created_at
    if created_at.tzinfo is None:
        created_at = created_at.replace(tzinfo=UTC)
    return Contacto.crear(
        id=row.id_contacto,
        nombre=row.nombre,
        email=row.email,
        sexo=row.sexo,
        intereses=row.intereses,
        telefono=row.telefono,
        mensaje=row.mensaje,
        created_at=created_at,
    )


def contacto_to_orm(contacto: Contacto) -> ContactoORM:
    """Translate domain Contacto entity into a new ORM row."""
    return ContactoORM(
        nombre=contacto.nombre.valor,
        email=contacto.email.valor if contacto.email else None,
        sexo=contacto.sexo.value if contacto.sexo else None,
        intereses=contacto.intereses.value if contacto.intereses else None,
        telefono=contacto.telefono.valor if contacto.telefono else None,
        mensaje=contacto.mensaje.valor if contacto.mensaje else None,
        created_at=contacto.created_at,
    )


def usuario_to_domain(row: UsuarioORM) -> UsuarioAdmin:
    """Translate ORM row into a domain UsuarioAdmin entity."""
    return UsuarioAdmin.crear(
        id=row.id,
        login=row.login,
        password_hash=row.password_hash,
    )


def usuario_to_orm(usuario: UsuarioAdmin) -> UsuarioORM:
    """Translate domain UsuarioAdmin entity into a new ORM row."""
    return UsuarioORM(
        login=usuario.login,
        password_hash=usuario.password_hash,
    )

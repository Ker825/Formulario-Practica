from __future__ import annotations

from sqlalchemy import func, select
from sqlalchemy.orm import Session, sessionmaker

from formulario.domain.entities.contacto import Contacto
from formulario.domain.entities.usuario_admin import UsuarioAdmin
from formulario.domain.exceptions import ContactoNoEncontrado
from formulario.infrastructure.persistence.mappers import (
    contacto_to_domain,
    contacto_to_orm,
    usuario_to_domain,
    usuario_to_orm,
)
from formulario.infrastructure.persistence.models import ContactoORM, UsuarioORM


class SqlAlchemyContactoRepository:
    """SQLAlchemy-backed implementation of ContactoRepository (SQLite & MySQL)."""

    def __init__(self, session_factory: sessionmaker[Session]) -> None:
        self._session_factory = session_factory

    def crear(self, contacto: Contacto) -> Contacto:
        with self._session_factory() as session:
            row = contacto_to_orm(contacto)
            session.add(row)
            session.commit()
            session.refresh(row)
            return contacto_to_domain(row)

    def obtener_por_id(self, contacto_id: int) -> Contacto | None:
        with self._session_factory() as session:
            row = session.get(ContactoORM, contacto_id)
            return contacto_to_domain(row) if row is not None else None

    def listar_paginado(
        self, cursor: int | None, limit: int
    ) -> tuple[list[Contacto], int | None, int]:
        with self._session_factory() as session:
            total = int(session.scalar(select(func.count()).select_from(ContactoORM)) or 0)
            stmt = select(ContactoORM).order_by(ContactoORM.id_contacto.desc())
            if cursor is not None:
                stmt = stmt.where(ContactoORM.id_contacto < cursor)
            rows = list(session.scalars(stmt.limit(limit + 1)).all())
            has_more = len(rows) > limit
            pagina = rows[:limit]
            next_cursor = pagina[-1].id_contacto if has_more and pagina else None
            return [contacto_to_domain(row) for row in pagina], next_cursor, total

    def actualizar(self, contacto: Contacto) -> Contacto:
        if contacto.id is None:
            raise ContactoNoEncontrado("No se encontró el contacto solicitado.")
        with self._session_factory() as session:
            row = session.get(ContactoORM, contacto.id)
            if row is None:
                raise ContactoNoEncontrado("No se encontró el contacto solicitado.")
            row.nombre = contacto.nombre.valor
            row.email = contacto.email.valor if contacto.email else None
            row.sexo = contacto.sexo.value if contacto.sexo else None
            row.intereses = contacto.intereses.value if contacto.intereses else None
            row.telefono = contacto.telefono.valor if contacto.telefono else None
            row.mensaje = contacto.mensaje.valor if contacto.mensaje else None
            session.commit()
            session.refresh(row)
            return contacto_to_domain(row)

    def eliminar(self, contacto_id: int) -> None:
        with self._session_factory() as session:
            row = session.get(ContactoORM, contacto_id)
            if row is None:
                raise ContactoNoEncontrado("No se encontró el contacto solicitado.")
            session.delete(row)
            session.commit()


class SqlAlchemyUsuarioRepository:
    """SQLAlchemy-backed implementation of UsuarioRepository."""

    def __init__(self, session_factory: sessionmaker[Session]) -> None:
        self._session_factory = session_factory

    def obtener_por_login(self, login: str) -> UsuarioAdmin | None:
        with self._session_factory() as session:
            stmt = select(UsuarioORM).where(UsuarioORM.login == login.strip().lower())
            row = session.scalar(stmt)
            return usuario_to_domain(row) if row is not None else None

    def guardar(self, usuario: UsuarioAdmin) -> UsuarioAdmin:
        with self._session_factory() as session:
            existing = session.scalar(
                select(UsuarioORM).where(UsuarioORM.login == usuario.login)
            )
            if existing is not None:
                existing.password_hash = usuario.password_hash
                session.commit()
                session.refresh(existing)
                return usuario_to_domain(existing)
            row = usuario_to_orm(usuario)
            session.add(row)
            session.commit()
            session.refresh(row)
            return usuario_to_domain(row)

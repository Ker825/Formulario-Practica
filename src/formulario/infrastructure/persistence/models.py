from __future__ import annotations

from datetime import UTC, datetime

from sqlalchemy import DateTime, Integer, String, Text
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    """Declarative base for SQLAlchemy ORM models."""


class ContactoORM(Base):
    """SQLAlchemy table mapping for contactos (compatible with SQLite and MySQL)."""

    __tablename__ = "contactos"

    id_contacto: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    nombre: Mapped[str] = mapped_column(String(100), nullable=False)
    email: Mapped[str | None] = mapped_column(String(254), nullable=True)
    sexo: Mapped[str | None] = mapped_column(String(32), nullable=True)
    intereses: Mapped[str | None] = mapped_column(String(64), nullable=True)
    telefono: Mapped[str | None] = mapped_column(String(10), nullable=True)
    mensaje: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(UTC),
    )


class UsuarioORM(Base):
    """SQLAlchemy table mapping for administrator accounts."""

    __tablename__ = "usuarios"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    login: Mapped[str] = mapped_column(String(64), unique=True, nullable=False)
    password_hash: Mapped[str] = mapped_column(String(255), nullable=False)

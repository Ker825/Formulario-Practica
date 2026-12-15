"""Initial tables for contactos and usuarios.

Revision ID: 0001_initial_tables
Revises:
Create Date: 2026-12-14 20:25:00
"""
from __future__ import annotations

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "0001_initial_tables"
down_revision: str | Sequence[str] | None = None
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.create_table(
        "contactos",
        sa.Column("id_contacto", sa.Integer(), autoincrement=True, nullable=False),
        sa.Column("nombre", sa.String(length=100), nullable=False),
        sa.Column("email", sa.String(length=254), nullable=True),
        sa.Column("sexo", sa.String(length=32), nullable=True),
        sa.Column("intereses", sa.String(length=64), nullable=True),
        sa.Column("telefono", sa.String(length=10), nullable=True),
        sa.Column("mensaje", sa.Text(), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.PrimaryKeyConstraint("id_contacto"),
    )
    op.create_table(
        "usuarios",
        sa.Column("id", sa.Integer(), autoincrement=True, nullable=False),
        sa.Column("login", sa.String(length=64), nullable=False),
        sa.Column("password_hash", sa.String(length=255), nullable=False),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("login", name="uq_usuarios_login"),
    )


def downgrade() -> None:
    op.drop_table("usuarios")
    op.drop_table("contactos")

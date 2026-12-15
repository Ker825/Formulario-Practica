from __future__ import annotations

from pathlib import Path

from alembic import command
from alembic.config import Config

from formulario.domain.entities.usuario_admin import UsuarioAdmin
from formulario.infrastructure.config import Settings
from formulario.infrastructure.persistence.database import crear_engine, crear_session_factory
from formulario.infrastructure.persistence.repositories import SqlAlchemyUsuarioRepository
from formulario.infrastructure.security.password_hasher import Argon2PasswordHasher


def run_migrations(database_url: str) -> None:
    """Apply pending Alembic migrations up to head."""
    root_dir = Path(__file__).resolve().parent.parent.parent
    alembic_ini = root_dir / "alembic.ini"
    cfg = Config(str(alembic_ini))
    cfg.set_main_option("sqlalchemy.url", database_url)
    cfg.set_main_option(
        "script_location",
        str(Path(__file__).resolve().parent / "infrastructure" / "migrations"),
    )
    command.upgrade(cfg, "head")


def seed_admin(settings: Settings | None = None) -> bool:
    """Ensure migrations are applied and create initial admin if missing.

    Returns True if a new admin user was created, False if it already existed.
    """
    cfg = settings or Settings()
    run_migrations(cfg.database_url)
    engine = crear_engine(cfg.database_url)
    try:
        session_factory = crear_session_factory(engine)
        repo = SqlAlchemyUsuarioRepository(session_factory)
        login_normalizado = cfg.admin_user.strip().lower()
        if repo.obtener_por_login(login_normalizado) is not None:
            return False
        hasher = Argon2PasswordHasher()
        admin = UsuarioAdmin.crear(
            login=login_normalizado,
            password_hash=hasher.hash(cfg.admin_password),
        )
        repo.guardar(admin)
        return True
    finally:
        engine.dispose()


if __name__ == "__main__":
    creado = seed_admin()
    if creado:
        print("Administrador inicial creado correctamente.")
    else:
        print("El administrador inicial ya existía; sin cambios.")

from __future__ import annotations

import re
from pathlib import Path

import pytest
from alembic import command
from alembic.config import Config
from fastapi.testclient import TestClient
from sqlalchemy import select

from formulario.infrastructure.config import Settings
from formulario.infrastructure.persistence.database import crear_engine, crear_session_factory
from formulario.infrastructure.persistence.models import ContactoORM, UsuarioORM
from formulario.main import create_app
from formulario.seed import seed_admin


def _extraer_csrf(html: str) -> str:
    match = re.search(r'name="csrf_token"\s+value="([^"]+)"', html)
    assert match is not None, "No se encontró el token CSRF en la respuesta HTML"
    return match.group(1)


@pytest.fixture()
def app_env(tmp_path: Path) -> tuple[TestClient, Settings]:
    db_path = tmp_path / "test_contactos.db"
    settings = Settings(
        database_url=f"sqlite:///{db_path}",
        secret_key="test-secret-key-for-integration-tests-32c",
        admin_user="admin",
        admin_password="PasswordSegura123",
        cookie_secure=False,
    )
    seed_admin(settings)
    app = create_app(settings)
    with TestClient(app) as client:
        yield client, settings


def _login_admin(client: TestClient, settings: Settings) -> None:
    login_page = client.get("/login")
    assert login_page.status_code == 200
    csrf = _extraer_csrf(login_page.text)
    resp = client.post(
        "/login",
        data={
            "csrf_token": csrf,
            "usuario": settings.admin_user,
            "password": settings.admin_password,
        },
        follow_redirects=False,
    )
    assert resp.status_code == 303
    assert resp.headers["location"] == "/admin/contactos"


class TestPublicContactFlowAC1:
    def test_crear_contacto_valido_persiste_y_muestra_confirmacion(
        self, app_env: tuple[TestClient, Settings]
    ) -> None:
        client, settings = app_env
        home = client.get("/")
        assert home.status_code == 200
        csrf = _extraer_csrf(home.text)

        resp = client.post(
            "/contactos",
            data={
                "csrf_token": csrf,
                "nombre": "María Fernanda",
                "email": "Maria@Example.COM",
                "sexo": "Mujer",
                "intereses": "Diseño Web",
                "telefono": "5512345678",
                "mensaje": "Hola desde FastAPI",
            },
        )
        assert resp.status_code == 201
        assert "Datos recibidos" in resp.text
        assert "María Fernanda" in resp.text
        assert "maria@example.com" in resp.text

        engine = crear_engine(settings.database_url)
        try:
            with crear_session_factory(engine)() as session:
                filas = list(session.scalars(select(ContactoORM)).all())
                assert len(filas) == 1
                assert filas[0].nombre == "María Fernanda"
                assert filas[0].email == "maria@example.com"
        finally:
            engine.dispose()

    def test_nombre_vacio_retorna_422_y_no_persiste(
        self, app_env: tuple[TestClient, Settings]
    ) -> None:
        client, settings = app_env
        home = client.get("/")
        csrf = _extraer_csrf(home.text)

        resp = client.post(
            "/contactos",
            data={
                "csrf_token": csrf,
                "nombre": "   ",
                "email": "test@example.com",
            },
        )
        assert resp.status_code == 422
        assert "El nombre es obligatorio" in resp.text
        assert "test@example.com" in resp.text

        engine = crear_engine(settings.database_url)
        try:
            with crear_session_factory(engine)() as session:
                assert list(session.scalars(select(ContactoORM)).all()) == []
        finally:
            engine.dispose()


class TestAdminAuthAC2:
    def test_rutas_admin_bloquean_anonimos_y_password_es_argon2(
        self, app_env: tuple[TestClient, Settings]
    ) -> None:
        client, settings = app_env
        for ruta in [
            "/admin/contactos",
            "/admin/contactos/1/editar",
            "/admin/contactos/1/eliminar",
        ]:
            resp = client.get(ruta, follow_redirects=False)
            assert resp.status_code == 303
            assert resp.headers["location"] == "/login"

        login_page = client.get("/login")
        csrf = _extraer_csrf(login_page.text)
        bad_login = client.post(
            "/login",
            data={"csrf_token": csrf, "usuario": "admin", "password": "wrong"},
        )
        assert bad_login.status_code == 401
        assert "Usuario o contraseña incorrectos" in bad_login.text

        engine = crear_engine(settings.database_url)
        try:
            with crear_session_factory(engine)() as session:
                user = session.scalar(select(UsuarioORM).where(UsuarioORM.login == "admin"))
                assert user is not None
                assert user.password_hash.startswith("$argon2")
                assert user.password_hash != settings.admin_password
        finally:
            engine.dispose()


class TestAdminListAndXSSAC3:
    def test_lista_vacia_y_paginacion_desc_con_escape_xss(
        self, app_env: tuple[TestClient, Settings]
    ) -> None:
        client, settings = app_env
        _login_admin(client, settings)

        vacia = client.get("/admin/contactos")
        assert vacia.status_code == 200
        assert "Todavía no hay contactos registrados" in vacia.text

        home = client.get("/")
        csrf = _extraer_csrf(home.text)
        xss_nombre = '<script>alert("xss")</script>'
        for i, nombre in enumerate([xss_nombre, "Segundo", "Tercero"], start=1):
            res = client.post(
                "/contactos",
                data={
                    "csrf_token": csrf,
                    "nombre": nombre,
                    "sexo": "NoEspecificado" if i == 1 else "Hombre",
                    "intereses": "Tecnologia",
                },
            )
            assert res.status_code == 201

        p1 = client.get("/admin/contactos?limit=2")
        assert p1.status_code == 200
        assert re.search(r"<th[^>]*>Sexo</th>", p1.text) is not None
        assert "Tercero" in p1.text
        assert "Segundo" in p1.text
        assert xss_nombre not in p1.text

        p2 = client.get("/admin/contactos?cursor=2&limit=2")
        assert p2.status_code == 200
        assert "&lt;script&gt;alert(&#34;xss&#34;)&lt;/script&gt;" in p2.text
        assert xss_nombre not in p2.text
        assert "No especificado" in p2.text


class TestAdminUpdateAC4:
    def test_editar_precarga_todos_los_campos_y_actualiza(
        self, app_env: tuple[TestClient, Settings]
    ) -> None:
        client, settings = app_env
        home = client.get("/")
        csrf_pub = _extraer_csrf(home.text)
        client.post(
            "/contactos",
            data={
                "csrf_token": csrf_pub,
                "nombre": "Sofía",
                "email": "sofia@example.com",
                "sexo": "Mujer",
                "intereses": "Programacion",
                "telefono": "5588990011",
                "mensaje": "Mensaje original",
            },
        )

        _login_admin(client, settings)
        edit_page = client.get("/admin/contactos/1/editar")
        assert edit_page.status_code == 200
        assert 'value="Sofía"' in edit_page.text
        assert 'value="sofia@example.com"' in edit_page.text
        assert 'value="5588990011"' in edit_page.text
        assert "Mensaje original</textarea>" in edit_page.text
        assert re.search(
            r'value="Programación"\s+selected', edit_page.text
        ) is not None
        assert re.search(
            r'value="Mujer"\s+checked', edit_page.text
        ) is not None

        csrf_admin = _extraer_csrf(edit_page.text)
        upd = client.post(
            "/admin/contactos/1/editar",
            data={
                "csrf_token": csrf_admin,
                "nombre": "Sofía Mendoza",
                "email": "sofia@example.com",
                "sexo": "Mujer",
                "intereses": "Programación",
                "telefono": "5588990011",
                "mensaje": "Mensaje original",
            },
            follow_redirects=False,
        )
        assert upd.status_code == 303
        assert upd.headers["location"] == "/admin/contactos?ok=updated"

        lista = client.get("/admin/contactos?ok=updated")
        assert "Los cambios del contacto se guardaron correctamente." in lista.text
        assert "Sofía Mendoza" in lista.text
        assert "5588990011" in lista.text
        assert "Mensaje original" in lista.text


class TestAdminDeleteAndCSRFAC5:
    def test_eliminar_requiere_post_con_csrf(
        self, app_env: tuple[TestClient, Settings]
    ) -> None:
        client, settings = app_env
        home = client.get("/")
        csrf_pub = _extraer_csrf(home.text)
        client.post(
            "/contactos",
            data={"csrf_token": csrf_pub, "nombre": "Para Borrar"},
        )

        _login_admin(client, settings)
        confirm_page = client.get("/admin/contactos/1/eliminar")
        assert confirm_page.status_code == 200
        assert "Para Borrar" in confirm_page.text

        # GET must never delete
        lista_antes = client.get("/admin/contactos")
        assert "Para Borrar" in lista_antes.text

        # POST without valid CSRF -> 403 and keeps row
        bad_del = client.post(
            "/admin/contactos/1/eliminar",
            data={"csrf_token": "token-invalido"},
        )
        assert bad_del.status_code == 403
        assert "Para Borrar" in client.get("/admin/contactos").text

        # POST with valid CSRF deletes row
        csrf_admin = _extraer_csrf(confirm_page.text)
        ok_del = client.post(
            "/admin/contactos/1/eliminar",
            data={"csrf_token": csrf_admin},
            follow_redirects=False,
        )
        assert ok_del.status_code == 303
        assert ok_del.headers["location"] == "/admin/contactos?ok=deleted"
        lista_despues = client.get("/admin/contactos?ok=deleted")
        assert "El contacto se eliminó correctamente." in lista_despues.text
        assert "Para Borrar" not in lista_despues.text

        # Unknown ok param must be ignored cleanly
        desconocido = client.get("/admin/contactos?ok=<script>alert(1)</script>")
        assert desconocido.status_code == 200
        assert "<script>alert(1)</script>" not in desconocido.text
        assert 'role="status"' not in desconocido.text


class TestMigrationsAndSeedAC6:
    def test_alembic_upgrade_downgrade_y_seed_idempotente(self, tmp_path: Path) -> None:
        db_url = f"sqlite:///{tmp_path / 'alembic_test.db'}"
        root = Path(__file__).resolve().parents[2]
        cfg = Config(str(root / "alembic.ini"))
        cfg.set_main_option("sqlalchemy.url", db_url)
        cfg.set_main_option(
            "script_location",
            str(root / "src" / "formulario" / "infrastructure" / "migrations"),
        )

        command.upgrade(cfg, "head")
        command.downgrade(cfg, "base")
        command.upgrade(cfg, "head")

        settings = Settings(
            database_url=db_url,
            secret_key="test-secret-key-for-migrations-32chars",
            admin_user="admin",
            admin_password="Password123",
        )
        assert seed_admin(settings) is True
        assert seed_admin(settings) is False

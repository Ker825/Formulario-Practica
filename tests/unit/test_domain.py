from __future__ import annotations

import pytest

from formulario.domain.entities.contacto import Contacto
from formulario.domain.entities.usuario_admin import UsuarioAdmin
from formulario.domain.exceptions import DatosContactoInvalidos
from formulario.domain.value_objects.email import Email
from formulario.domain.value_objects.interes import Interes
from formulario.domain.value_objects.mensaje import Mensaje
from formulario.domain.value_objects.nombre import Nombre
from formulario.domain.value_objects.sexo import Sexo
from formulario.domain.value_objects.telefono import Telefono


class TestValueObjects:
    def test_nombre_strips_and_accepts_valid(self) -> None:
        nombre = Nombre.crear("  Ana López  ")
        assert nombre.valor == "Ana López"

    @pytest.mark.parametrize("raw", ["", "   ", "a" * 101])
    def test_nombre_rejects_empty_or_too_long(self, raw: str) -> None:
        with pytest.raises(DatosContactoInvalidos):
            Nombre.crear(raw)

    def test_email_normalizes_to_lowercase(self) -> None:
        email = Email.crear("  Ana.Lopez@Example.COM  ")
        assert email.valor == "ana.lopez@example.com"

    @pytest.mark.parametrize(
        "raw",
        ["", "no-es-correo", "a@b", "@dom.com", "a@" + "b" * 255 + ".com"],
    )
    def test_email_rejects_invalid_format(self, raw: str) -> None:
        with pytest.raises(DatosContactoInvalidos):
            Email.crear(raw)

    def test_telefono_accepts_10_digits(self) -> None:
        tel = Telefono.crear(" 5512345678 ")
        assert tel.valor == "5512345678"

    @pytest.mark.parametrize("raw", ["123456789", "12345678901", "551234567a", "55-1234-5678"])
    def test_telefono_rejects_non_10_digits(self, raw: str) -> None:
        with pytest.raises(DatosContactoInvalidos):
            Telefono.crear(raw)

    @pytest.mark.parametrize(
        ("raw", "expected"),
        [
            ("Hombre", Sexo.HOMBRE),
            ("hombre", Sexo.HOMBRE),
            ("Mujer", Sexo.MUJER),
            ("NoEspecificado", Sexo.NO_ESPECIFICADO),
            ("No Especificado", Sexo.NO_ESPECIFICADO),
            ("no_especificado", Sexo.NO_ESPECIFICADO),
            ("", None),
            (None, None),
        ],
    )
    def test_sexo_normalizes_legacy_values(self, raw: str | None, expected: Sexo | None) -> None:
        assert Sexo.from_raw(raw) == expected

    def test_sexo_rejects_unknown_value(self) -> None:
        with pytest.raises(DatosContactoInvalidos):
            Sexo.from_raw("OtroGenero")

    @pytest.mark.parametrize(
        ("raw", "expected"),
        [
            ("Tecnologia", Interes.TECNOLOGIA),
            ("Tecnología", Interes.TECNOLOGIA),
            ("Programacion", Interes.PROGRAMACION),
            ("Programación", Interes.PROGRAMACION),
            ("Diseño Web", Interes.DISENO_WEB),
            ("Educacion", Interes.EDUCACION),
            ("Educación", Interes.EDUCACION),
            ("Otro", Interes.OTRO),
            ("", None),
            (None, None),
        ],
    )
    def test_interes_normalizes_unaccented_values(
        self, raw: str | None, expected: Interes | None
    ) -> None:
        assert Interes.from_raw(raw) == expected

    def test_interes_rejects_unknown_value(self) -> None:
        with pytest.raises(DatosContactoInvalidos):
            Interes.from_raw("Finanzas")

    def test_mensaje_strips_and_limits_length(self) -> None:
        msg = Mensaje.crear("  Hola mundo  ")
        assert msg.valor == "Hola mundo"
        with pytest.raises(DatosContactoInvalidos):
            Mensaje.crear("x" * 1001)


class TestEntities:
    def test_contacto_actualizar_preserves_invariants(self) -> None:
        contacto = Contacto.crear(
            nombre="Juan",
            email="juan@example.com",
            sexo="Hombre",
            intereses="Tecnologia",
            telefono="5512345678",
            mensaje="Hola",
        )
        contacto.actualizar(
            nombre="Juan Pérez",
            email=None,
            sexo="NoEspecificado",
            intereses="Programacion",
            telefono="5500001111",
            mensaje="Actualizado",
        )
        assert contacto.nombre.valor == "Juan Pérez"
        assert contacto.email is None
        assert contacto.sexo == Sexo.NO_ESPECIFICADO
        assert contacto.intereses == Interes.PROGRAMACION
        assert contacto.telefono is not None and contacto.telefono.valor == "5500001111"
        assert contacto.mensaje is not None and contacto.mensaje.valor == "Actualizado"

    def test_usuario_admin_normalizes_login(self) -> None:
        admin = UsuarioAdmin.crear(login="  AdminUser ", password_hash="$argon2id$hash")
        assert admin.login == "adminuser"
        with pytest.raises(DatosContactoInvalidos):
            UsuarioAdmin.crear(login="   ", password_hash="hash")

from __future__ import annotations

import pytest

from formulario.application.dto.contacto_dto import (
    ActualizarContactoCommand,
    CrearContactoCommand,
)
from formulario.application.use_cases.actualizar_contacto import ActualizarContacto
from formulario.application.use_cases.autenticar_admin import AutenticarAdmin
from formulario.application.use_cases.crear_contacto import CrearContacto
from formulario.application.use_cases.eliminar_contacto import EliminarContacto
from formulario.application.use_cases.listar_contactos import ListarContactos
from formulario.application.use_cases.obtener_contacto import ObtenerContacto
from formulario.domain.entities.contacto import Contacto
from formulario.domain.entities.usuario_admin import UsuarioAdmin
from formulario.domain.exceptions import (
    ContactoNoEncontrado,
    CredencialesInvalidas,
    DatosContactoInvalidos,
)


class FakeContactoRepo:
    def __init__(self) -> None:
        self._items: dict[int, Contacto] = {}
        self._seq = 0

    def crear(self, contacto: Contacto) -> Contacto:
        self._seq += 1
        contacto.id = self._seq
        self._items[self._seq] = contacto
        return contacto

    def obtener_por_id(self, contacto_id: int) -> Contacto | None:
        return self._items.get(contacto_id)

    def listar_paginado(
        self, cursor: int | None, limit: int
    ) -> tuple[list[Contacto], int | None, int]:
        ordenados = sorted(
            self._items.values(),
            key=lambda c: c.id or 0,
            reverse=True,
        )
        total = len(ordenados)
        if cursor is not None:
            ordenados = [c for c in ordenados if (c.id or 0) < cursor]
        pagina = ordenados[:limit]
        next_cursor = pagina[-1].id if len(ordenados) > limit and pagina else None
        return pagina, next_cursor, total

    def actualizar(self, contacto: Contacto) -> Contacto:
        if contacto.id is None or contacto.id not in self._items:
            raise ContactoNoEncontrado("No encontrado")
        self._items[contacto.id] = contacto
        return contacto

    def eliminar(self, contacto_id: int) -> None:
        self._items.pop(contacto_id, None)


class FakeUsuarioRepo:
    def __init__(self) -> None:
        self._users: dict[str, UsuarioAdmin] = {}

    def obtener_por_login(self, login: str) -> UsuarioAdmin | None:
        return self._users.get(login.strip().lower())

    def guardar(self, usuario: UsuarioAdmin) -> UsuarioAdmin:
        if usuario.id is None:
            usuario.id = len(self._users) + 1
        self._users[usuario.login] = usuario
        return usuario


class FakeHasher:
    def hash(self, plain: str) -> str:
        return f"hashed::{plain}"

    def verify(self, plain: str, hashed: str) -> bool:
        return hashed == f"hashed::{plain}"


class TestContactUseCases:
    def test_crear_y_obtener_contacto(self) -> None:
        repo = FakeContactoRepo()
        crear = CrearContacto(repo)
        obtener = ObtenerContacto(repo)

        creado = crear.ejecutar(
            CrearContactoCommand(
                nombre="Lucía",
                email="Lucia@Example.COM",
                sexo="Mujer",
                intereses="Tecnologia",
                telefono="5512345678",
                mensaje="Hola",
            )
        )
        assert creado.id == 1
        assert creado.email == "lucia@example.com"
        assert creado.intereses == "Tecnología"

        leido = obtener.ejecutar(1)
        assert leido.nombre == "Lucía"

    def test_crear_rechaza_nombre_vacio(self) -> None:
        repo = FakeContactoRepo()
        crear = CrearContacto(repo)
        with pytest.raises(DatosContactoInvalidos):
            crear.ejecutar(CrearContactoCommand(nombre="   "))

    def test_listar_ordena_desc_y_pagina_por_cursor(self) -> None:
        repo = FakeContactoRepo()
        crear = CrearContacto(repo)
        for i in range(1, 6):
            crear.ejecutar(CrearContactoCommand(nombre=f"Persona {i}"))

        listar = ListarContactos(repo)
        p1 = listar.ejecutar(cursor=None, limit=2)
        assert [c.id for c in p1.items] == [5, 4]
        assert p1.next_cursor == 4
        assert p1.total == 5

        p2 = listar.ejecutar(cursor=p1.next_cursor, limit=2)
        assert [c.id for c in p2.items] == [3, 2]
        assert p2.next_cursor == 2

        p3 = listar.ejecutar(cursor=p2.next_cursor, limit=2)
        assert [c.id for c in p3.items] == [1]
        assert p3.next_cursor is None

    def test_actualizar_contacto_existente_y_falla_si_no_existe(self) -> None:
        repo = FakeContactoRepo()
        creado = CrearContacto(repo).ejecutar(
            CrearContactoCommand(nombre="Carlos", telefono="5511112222")
        )
        actualizar = ActualizarContacto(repo)

        actualizado = actualizar.ejecutar(
            ActualizarContactoCommand(
                id=creado.id,
                nombre="Carlos Ruiz",
                email="carlos@example.com",
                sexo="Hombre",
                intereses="Educacion",
                telefono="5511112222",
                mensaje="Editado",
            )
        )
        assert actualizado.nombre == "Carlos Ruiz"
        assert actualizado.intereses == "Educación"

        with pytest.raises(ContactoNoEncontrado):
            actualizar.ejecutar(
                ActualizarContactoCommand(id=999, nombre="Nadie")
            )

    def test_eliminar_contacto(self) -> None:
        repo = FakeContactoRepo()
        creado = CrearContacto(repo).ejecutar(CrearContactoCommand(nombre="Temporal"))
        eliminar = EliminarContacto(repo)

        eliminar.ejecutar(creado.id)
        with pytest.raises(ContactoNoEncontrado):
            ObtenerContacto(repo).ejecutar(creado.id)
        with pytest.raises(ContactoNoEncontrado):
            eliminar.ejecutar(creado.id)


class TestAutenticarAdmin:
    def test_autentica_usuario_valido_y_rechaza_invalido(self) -> None:
        repo = FakeUsuarioRepo()
        hasher = FakeHasher()
        repo.guardar(UsuarioAdmin.crear(login="Admin", password_hash=hasher.hash("secreto")))

        use_case = AutenticarAdmin(repo, hasher)
        admin = use_case.ejecutar("  ADMIN ", "secreto")
        assert admin.login == "admin"

        with pytest.raises(CredencialesInvalidas):
            use_case.ejecutar("admin", "incorrecto")
        with pytest.raises(CredencialesInvalidas):
            use_case.ejecutar("desconocido", "secreto")

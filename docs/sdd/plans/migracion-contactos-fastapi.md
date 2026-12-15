---
type: plan
title: Plan — Migración del Sistema de Contactos a FastAPI
slug: migracion-contactos-fastapi
timestamp: 2026-12-14T20:20:00Z
status: approved
---

# Plan — Migración del Sistema de Contactos a FastAPI

> Spec: `docs/sdd/specs/migracion-contactos-fastapi.md` | Rules: `docs/RULES.md` | Design: `docs/DESIGN.md`

## 0. Global Constraints (Verbatim)
- **Runtime / Canon:** Python >= 3.14, `uv` (`uv.lock`), FastAPI + Jinja2 SSR + Tailwind CSS v4 (Apple Dark Mode en `docs/DESIGN.md`).
- **Hexagonal Boundaries:** `domain/` cero imports de frameworks/ORM/HTTP; `application/` solo importa `domain/` y sus puertos; `presentation/` nunca llama repositorios ni SQL directo; `main.py` único Composition Root; cero `assert` fuera de `tests/`.
- **Security / Auth:** fail-closed; contraseñas con Argon2 (`pwdlib[argon2]`); cookies `HttpOnly`, `SameSite=Lax`, `Secure` configurable; tokens CSRF en todo `POST`; escape HTML automático en Jinja2; cero secretos o `.db` en el repositorio.
- **Must Not (Anti-Goodhart):** nunca debilitar tests o `AC`s, saltar CSRF/auth, ni agregar dependencias fuera de plan.
- **Authorship:** Sin trailers AI `Co-Authored-By` en commits o PRs.

## 1. Context, Scope & Impact Surface
- **Covered criteria:** `AC1`, `AC2`, `AC3`, `AC4`, `AC5`, `AC6`.
- **Out of scope:** registro público de admins, SMTP real, recuperación de contraseña, exportación CSV/PDF, SPA separada, despliegue en la nube.
- **Blast radius (6 superficies):**
  - *Code callers:* reemplaza prototipo en `src/formulario/backend/` y `src/formulario/frontend/` por capas `domain/`, `application/`, `infrastructure/`, `presentation/`, `seed.py` y `main.py`.
  - *Data / migrations:* Alembic `0001_initial_tables.py` crea `contactos` y `usuarios` compatibles con SQLite y MySQL (`String(N)` explícitos).
  - *Interfaces / contracts:* rutas SSR (`GET /`, `POST /contactos`, `GET/POST /login`, `POST /logout`, `GET /admin/contactos`, `GET/POST /admin/contactos/{id}/editar`, `GET/POST /admin/contactos/{id}/eliminar`).
  - *Tests:* `tests/unit/test_domain.py`, `tests/unit/test_use_cases.py`, `tests/integration/test_web_flows.py`.
  - *Docs / Deletion Zone:* actualizar `docs/TASKS.md`, `docs/wiki/log.md` y registrar rutas retiradas del prototipo en `Deletion Zone`.
  - *Release / rollback:* `uv run alembic downgrade -1` / `base` y borrado de `.db` local de prueba.

## 2. Architecture & Contracts
```text
[Jinja2 + Tailwind v4 Dark] --> [FastAPI Routers (public/auth/admin)]
                                         |
                                         v
[Use Cases (Crear, Listar, Obtener, Actualizar, Eliminar, Autenticar)] --> [Domain (Contacto, UsuarioAdmin, VOs)]
                                         |
                                         v
[SQLAlchemy 2.0 Repos + Argon2 + SessionManager] --> [SQLite (default) | MySQL (.env)]
```
- `CrearContacto(cmd) -> ContactoDTO | DatosContactoInvalidos`
- `ListarContactos(cursor, limit=20) -> PaginaContactosDTO`
- `ObtenerContacto(id) -> ContactoDTO | ContactoNoEncontrado`
- `ActualizarContacto(cmd) -> ContactoDTO | ContactoNoEncontrado | DatosContactoInvalidos`
- `EliminarContacto(id) -> None | ContactoNoEncontrado`
- `AutenticarAdmin(login, password) -> UsuarioAdmin | CredencialesInvalidas`

## 3. Data Model, Migration & Rollback
- **Key entities:** `contactos(id_contacto PK, nombre String(100) NN, email String(254), sexo String(32), intereses String(64), telefono String(10), mensaje Text, created_at DateTime)` y `usuarios(id PK, login String(64) UQ NN, password_hash String(255) NN)`.
- **Migration:** `0001_initial_tables.py` en `src/formulario/infrastructure/migrations/versions/`.
- **Rollback & Recovery (Tier 2):** `uv run alembic downgrade base` revierte ambas tablas limpiamente (`DROP TABLE contactos`, `DROP TABLE usuarios`). En caso de fallo de semilla, `seed.py` es idempotente y no borra datos existentes.

## 4. Testing Strategy
| Criterion | Level | Asserts | Mocked (external boundaries only) |
| :--- | :--- | :--- | :--- |
| AC1 | unit + integration | Validación de VOs, persistencia y confirmación HTML | Repos en memoria solo en unitarios; SQLite real en integración |
| AC2 | integration | Redirección anónima a `/login`, Argon2 no texto plano, 401 en error | Ninguno (SQLite temporal real) |
| AC3 | integration | Orden DESC, cursor pagination, estado vacío, escape XSS | Ninguno |
| AC4 | integration | Precarga de los 6 campos en GET y actualización sin borrar campos | Ninguno |
| AC5 | integration | GET confirmación seguro, POST sin CSRF -> 403, POST con CSRF elimina | Ninguno |
| AC6 | integration + CLI | `alembic upgrade/downgrade/upgrade`, `seed.py` idempotente, `pytest/ruff/mypy` | Ninguno |

## 5. Sequencing & Risks
- **Task order:** `T002` (deps/config) -> `T003` (domain + unit) -> `T004` (application + unit) -> `T005` (infra + alembic + seed) -> `T006` (Tailwind v4 + templates + routers + main) -> `T007` (integration tests + README + cleanup + verify).
- **Key risks:** compatibilidad de wheels en Python 3.14 o descarga de `@tailwindcss/cli` vía `pnpm dlx` -> verificar ambas al inicio de `T002` y `T006`.

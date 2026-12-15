# Architecture — Formulario de Contactos

> Updated: 2026-12-14 | Source-grounded against `pyproject.toml`, `uv.lock` y diseño hexagonal acordado

## 1. Visión General y Flujo de Datos
Monolito modular con **Arquitectura Hexagonal (Ports & Adapters)** y renderizado SSR en FastAPI + Jinja2.

```text
[Navegador (HTML + Tailwind v4 Dark)]
        |
        v
[Presentation (FastAPI Routers + Jinja2 + Pydantic + CSRF)]
        |  (Driving Ports / Use Cases)
        v
[Application (Use Cases + DTOs + Output Ports)] ---> [Domain (Entities + VOs + Exceptions)]
        |  (Driven Adapters)
        v
[Infrastructure (SQLAlchemy 2.0 Repos + Argon2 + Sessions)] ---> [SQLite (local/test) | MySQL (prod)]
```

## 2. Stack Real
| Capa | Tecnología y Versión | Propósito |
| :--- | :--- | :--- |
| **Frontend** | Jinja2 (SSR) + CSS + Tailwind CSS v4 (CSS precompilado) | Vistas públicas y panel admin en Apple Dark Mode |
| **Backend / Core** | Python 3.14+ + FastAPI (`>=0.162.5`) + Pydantic v2 | Validación en borde, casos de uso y controladores HTTP |
| **Persistencia** | SQLAlchemy 2.0 + Alembic (`sqlite3` nativo / `pymysql` para MySQL) | Repositorios desacoplados y migraciones versionadas |
| **Auth / Seguridad** | `pwdlib[argon2]` + sesiones firmadas (`itsdangerous`) + CSRF | Login de administrador seguro y protección de formularios |
| **Calidad** | `pytest`, `httpx`, `ruff`, `mypy` | TDD, pruebas de integración y verificación estática |

## 3. Estructura de Carpetas Objetivo
```text
src/formulario/
├── domain/                  # Entidades (Contacto, UsuarioAdmin), VOs (Email, Telefono, Sexo, Interes), Excepciones
├── application/             # Ports (out), DTOs (Commands/Results), Use Cases (CRUD + Auth)
├── infrastructure/          # SQLAlchemy models/mappers/repos, Argon2 hasher, Session/CSRF, Settings
├── presentation/            # FastAPI routers (web público, auth, admin), schemas Pydantic, error handlers
│   ├── templates/           # Plantillas Jinja2 (base, formulario, confirmacion, login, admin lista/editar/eliminar)
│   └── static/              # css/input.css, css/app.css (Tailwind v4 compilado), js/
├── seed.py                  # Script idempotente para crear admin inicial en local/escuela
└── main.py                  # Composition Root (wire de repositorios, casos de uso y routers)
```

## 4. Decisiones Arquitectónicas (ADRs)
- Pendiente de registrar ADRs solo si surgen decisiones irreversibles no obvias durante la implementación.

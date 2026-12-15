# Development Rules — Formulario de Contactos

> Invariantes estrictos y verificables (< 60 líneas). Leer siempre antes de editar código.
> Updated: 2026-12-14

## 1. Stack Canónico y Comandos
- **Lenguaje / Runtime:** Python 3.14+ (verificado en `pyproject.toml` y `.python-version`).
- **Gestor de paquetes:** `uv` (`uv.lock` es el único lockfile; nunca mezclar con `pip freeze` manual).
- **Frontend:** FastAPI + Jinja2 (SSR) + CSS + Tailwind CSS v4 (CSS precompilado en `static/css/app.css`).
- **Persistencia:** SQLAlchemy 2.0 + Alembic (SQLite por defecto en local/pruebas; MySQL vía `DATABASE_URL`).
- **Comandos de verificación:**
  - `test`: `uv run pytest`
  - `lint / typecheck`: `uv run ruff check . && uv run mypy src`
  - `run`: `uv run python -m uvicorn formulario.main:app --reload`

## 2. Invariantes de Arquitectura y Seguridad
1. **Regla de dependencias (Hexagonal):** `domain/` no importa frameworks, ORM ni HTTP; `application/` depende solo de `domain/` y sus puertos; `presentation/` nunca llama repositorios ni SQL directo; `main.py` es el único Composition Root.
2. **Cero `assert` en producción:** nunca usar `assert` fuera de `tests/`; lanzar excepciones tipadas de dominio.
3. **Secretos y GitHub público:** nunca commitear `.env`, archivos `*.db`, contraseñas ni claves; documentar variables en `.env.example`.
4. **Seguridad web:** contraseñas hasheadas con Argon2, sesiones en cookie `HttpOnly` + `SameSite=Lax`, protección CSRF en todos los `POST`, y escape automático de Jinja2.
5. **Autoría:** los commits pertenecen al usuario humano; nunca agregar trailers `Co-Authored-By` de IA.
6. **Alto riesgo (Tier 2):** cambios en `auth`, `migrations`, `ci` o `secrets` requieren especificación ASDD aprobada y pausa explícita en Decision Queue.

## 3. Disciplina de Evidencia y Diseño
- Nunca marcar una tarea como completada sin salida observada de pruebas y linters.
- Toda interfaz debe respetar estrictamente los tokens, tipografía y estados de [docs/DESIGN.md](./DESIGN.md) (Apple Dark Mode).

# Project Tasks — Formulario de Contactos

> Updated: 2026-12-14 | Synced at milestones (not per commit)

## Summary
| Phase | Total | Done | Blocked | Pending |
| :--- | :---: | :---: | :---: | :---: |
| Phase 1: Especificación y Diseño | 2 | 2 | 0 | 0 |
| Phase 2: Implementación y Verificación | 6 | 6 | 0 | 0 |

## Phase 1: Especificación y Diseño
| ID | [P] | Task | Done-check (command/test) | Trace (AC) | Risk | Status | Evidence |
| :--- | :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| T000 | | Crear memoria base (`RULES.md`, `DESIGN.md`, `ARCHITECTURE.md`, `PRD.md`, `wiki/`) | `shiori-docs.mjs audit .` exits 0 | Setup | T0 | Done | Base docs creados |
| T001 | | Redactar y aprobar Spec ASDD + Plan (`migracion-contactos-fastapi.md`) | `shiori-docs.mjs spec-gate` PASS + aprobación humana | AC1-AC6 | T2 | Done | Spec aprobado y plan ejecutado |

## Phase 2: Implementación y Verificación
| ID | [P] | Task | Done-check (command/test) | Trace (AC) | Risk | Status | Evidence |
| :--- | :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| T002 | | Configurar dependencias `uv`, `pyproject.toml`, `.gitignore` y `.env.example` | `uv sync` + `ruff`/`mypy` configurados | AC6 | T0 | Done | Dependencias instaladas |
| T003 | | Implementar capa `domain/` (Entidades, VOs, Excepciones) + TDD | `uv run pytest tests/unit/test_domain.py` | AC1, AC4 | T1 | Done | 38 unit tests PASSED |
| T004 | | Implementar capa `application/` (Ports, DTOs, Use Cases) + TDD | `uv run pytest tests/unit/test_use_cases.py` | AC1-AC5 | T1 | Done | 6 unit tests PASSED |
| T005 | | Implementar `infrastructure/` (SQLAlchemy SQLite/MySQL, Argon2, Session/CSRF, Alembic, `seed.py`) | `alembic upgrade head && python -m formulario.seed` | AC2, AC5, AC6 | T2 | Done | Migraciones y seed exitosos |
| T006 | | Implementar `presentation/` (Jinja2 Apple Dark Mode, Tailwind v4 `app.css`, routers, `main.py`) | `pnpm dlx @tailwindcss/cli` compila `app.css` | AC1-AC5 | T1 | Done | `app.css` compilado + routers activos |
| T007 | | Pruebas de integración (`AC1`-`AC6`), `README.md`, `ruff`, `mypy` y `audit` | `pytest -v && ruff check . && mypy src` | AC1-AC6 | T2 | Done | 51 passed, ruff 0, mypy 0 (49 files) |

## Deletion Zone (Intentional Removals)
> Paths listed here must NEVER be recreated unless a new approved ADR reverses the removal (`shiori-docs.mjs audit` enforces this).
| Path / Concept | Reason Removed | Replacement | Revisit Condition |
| :--- | :--- | :--- | :--- |
| `src/formulario/backend/helpers/contacto_helper.py` | Validación duplicada del prototipo inicial en memoria | Value Objects en `src/formulario/domain/value_objects/` | Solo vía ADR aprobado |
| `src/formulario/frontend/static/main..js` | Archivo vacío/con typo del prototipo inicial | `src/formulario/presentation/static/js/formulario.js` | Solo vía ADR aprobado |

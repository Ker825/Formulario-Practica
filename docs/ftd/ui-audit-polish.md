---
task: ui-audit-polish
author: Ker825
branch: main
status: done
updated: 2026-12-14
---

# FTD — Pulido de Auditoría UI/UX (impeccable + kirei-ui)

## Intent
Resolver los 7 hallazgos P1/P2 de la auditoría visual y técnica: cascada CSS en Tailwind v4 (`@layer components` + botón compacto `.apple-btn-sm`), `prefers-reduced-motion` sin kill global, banner de éxito tras editar/eliminar en admin, jerarquía sin encabezados repetidos, eje izquierdo consistente en formulario, radio pills con ancho natural sin hex hardcodeado y vista móvil apilada sin scroll horizontal en la tabla.

## Scope
- **In:** `src/formulario/presentation/static/css/input.css`, `app.css`, `src/formulario/presentation/routers/admin.py`, `src/formulario/presentation/templates/admin/lista.html`, `src/formulario/presentation/templates/formulario.html`, `src/formulario/presentation/templates/admin/editar.html`, `tests/integration/test_web_flows.py`.
- **Out:** Cambios en dominio, casos de uso, esquema de BD o nuevas rutas.

## Checklist
- [x] Step 1: Crear `docs/ftd/ui-audit-polish.md` — *Proof:* archivo creado y validado con `shiori-docs.mjs audit`.
- [x] Step 2: Envolver `.apple-*` en `@layer components`, agregar `.apple-btn-sm`, `::selection`/`caret-color` y corregir `prefers-reduced-motion` en `input.css` — *Proof:* `pnpm dlx @tailwindcss/cli` compiló `app.css` en 120ms sin errores.
- [x] Step 3: Añadir estado `Success` seguro por allowlist en `admin.py`, actualizar `lista.html` (jerarquía + cards móviles), `formulario.html` y `editar.html` — *Proof:* cambios aplicados sin hex hardcodeados.
- [x] Step 4: Actualizar pruebas de integración y verificar `pytest`, `ruff`, `mypy` y `shiori-docs audit` — *Proof:* 51/51 tests, `ruff=0`, `mypy=0`, `audit ok: true`.

## Evidence
- `pnpm dlx @tailwindcss/cli -i src/formulario/presentation/static/css/input.css -o src/formulario/presentation/static/css/app.css --minify` -> `tailwindcss v4.3.5`, `Done in 120ms`.
- `uv run pytest -v` -> `51 passed in 3.74s`.
- `uv run ruff check .` -> `All checks passed!`.
- `uv run mypy src` -> `Success: no issues found in 49 source files`.

## Next
Ninguno; FTD completado y verificado.

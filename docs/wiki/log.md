# Memory Change Log (`log.md`)

> Reverse chronological log (newest at the top). Append-only: never silently delete prior entries (use `[Corrected]` notes or redact secrets/PII in place).

## 2026-12-14
- **[Updated]** [docs/ftd/ui-audit-polish.md](../ftd/ui-audit-polish.md), [input.css](../../src/formulario/presentation/static/css/input.css), [lista.html](../../src/formulario/presentation/templates/admin/lista.html) — Pulido UI/UX completo por FTD (capas Tailwind v4, botón compacto en sub-nav, reduced-motion sin kill global, banner `role="status"` en admin, eje izquierdo en formulario, radio pills flexibles y tarjetas móviles).
- **[Updated]** [docs/sdd/specs/migracion-contactos-fastapi.md](../sdd/specs/migracion-contactos-fastapi.md), [docs/TASKS.md](../TASKS.md) — Spec aprobada, plan creado en [docs/sdd/plans/migracion-contactos-fastapi.md](../sdd/plans/migracion-contactos-fastapi.md), implementación hexagonal completa en FastAPI + Tailwind v4 Apple Dark Mode y verificación en verde (51/51 tests, ruff, mypy).
- **[Created]** [docs/RULES.md](../RULES.md), [docs/DESIGN.md](../DESIGN.md), [docs/ARCHITECTURE.md](../ARCHITECTURE.md), [docs/PRD.md](../PRD.md), [docs/TASKS.md](../TASKS.md), [docs/wiki/index.md](./index.md) — Bootstrap inicial de memoria del proyecto tras inspección de `pyproject.toml`, `src/formulario/` y `Apple.md` en modo oscuro.
- **[Created]** [docs/sdd/specs/migracion-contactos-fastapi.md](../sdd/specs/migracion-contactos-fastapi.md) — Borrador inicial de especificación ASDD para migración completa del proyecto PHP `contactos/` a FastAPI.

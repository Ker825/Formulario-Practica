# FTD — Unslop y Auditoría Visual (Apple Dark Mode)

> Lane: FTD (Fast-Track) · Scope: `src/formulario/presentation/{templates,static}` y `docs/DESIGN.md` (sin cambios Tier 2).
> Updated: 2026-12-14

## 1. Triage
- **Severidad:** Light slop (Polish mode). La arquitectura visual Apple Dark Mode de [docs/DESIGN.md](../DESIGN.md) es coherente; se corrigieron hallazgos puntuales de contraste WCAG AA, objetivos táctiles, accesibilidad de teclado/formularios, micro-interacciones hover, tipografía y copy.

## 2. Hallazgos Corregidos
1. **Contraste WCAG AA (`R-25`):** `--color-ink-subtle` subido de `#7a7a7a` (3.34:1–3.56:1) a `#98989d` (4.99:1–5.33:1); agregado `--color-status-error-text: #ff6961` (4.78:1–5.29:1 sobre oscuro/alerta frente a 3.90:1–4.38:1 de `#ff453a`).
2. **Objetivos táctiles (`R-03`):** `min-h-[44px]` en enlaces de `global-nav`, subnav, botón `Nuevo contacto` (antes `36px`), `Cerrar sesión`, `Editar` y `Eliminar`.
3. **Teclado y A11y (`R-32`, `R-39`):** skip link (`Saltar al contenido`) + `#main-content`, `aria-current="page"` en nav activa, `prefers-reduced-motion`, `<meta name="description">` y `theme-color`, y sincronización de `aria-invalid` + `aria-describedby` en `formulario.js`.
4. **Copy y R-02:** eliminados 5 em dashes (`—`) en `admin/lista.html`, removido stack técnico del footer, eliminado `placeholder="admin"` en `login.html`, encabezados en sentence case y CTA específico (`Registrar contacto`).
5. **Micro-detalles (`kirei-ui`):** estados `:hover` y curva `cubic-bezier(0.22, 1, 0.36, 1)` en botones/inputs/radios (`:has(:checked)`), chevron nativo limpio en `<select>`, `tabular-nums` en IDs/teléfonos/totales, `text-wrap: balance/pretty` y estados de carga en todos los formularios.

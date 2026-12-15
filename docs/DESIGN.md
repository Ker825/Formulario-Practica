# Design System — Formulario de Contactos (Apple Dark Mode)

> Adaptado de `Apple.md` (Apple-design-analysis) en modo oscuro exclusivo.
> Updated: 2026-12-14

## 1. Principios Visuales y Accesibilidad
- **Estética Apple Dark Mode:** la interfaz retrocede para que el contenido y el formulario respiren. Cero gradientes decorativos, cero sombras en tarjetas, botones o textos.
- **Jerarquía:** una sola acción primaria por vista en Action Blue (`#0066cc` pill); la separación entre secciones ocurre por micro-pasos de superficie oscura (`#000000` -> `#252527` -> `#272729` -> `#2a2a2c`), no por cajas recargadas.
- **Accesibilidad mínima:** contraste WCAG AA en todos los textos sobre oscuro, navegación completa por teclado, objetivos táctiles mínimos de `44x44px` y anillo de foco visible `2px solid #0071e3`.

## 2. Tokens de Color (Tailwind v4 `@theme`)
| Token | Valor | Uso |
| :--- | :--- | :--- |
| `--color-surface-black` | `#000000` | Barra de navegación global (`global-nav`) |
| `--color-surface-canvas` | `#161617` | Lienzo base de página en modo oscuro |
| `--color-surface-tile-3` | `#252527` | Superficie secundaria profunda / pie de página |
| `--color-surface-tile-1` | `#272729` | Tarjeta principal de formulario y tabla admin |
| `--color-surface-tile-2` | `#2a2a2c` | Campos de entrada, filas hover/alternas, chips |
| `--color-hairline-dark` | `rgba(255, 255, 255, 0.12)` | Borde fino 1px en tarjetas, inputs y divisores |
| `--color-ink-primary` | `#ffffff` | Títulos, etiquetas y texto principal |
| `--color-ink-muted` | `#cccccc` | Subtítulos, descripciones y metadatos |
| `--color-ink-subtle` | `#98989d` | Placeholders, IDs y texto legal (`fine-print`, WCAG AA >= 4.99:1) |
| `--color-primary` | `#0066cc` | Botón primario pill (único color de acento) |
| `--color-primary-focus` | `#0071e3` | Anillo de foco (`outline: 2px solid`), hover primario y borde activo |
| `--color-primary-on-dark` | `#2997ff` | Enlaces de texto inline sobre superficies oscuras |
| `--color-status-success` | `#30d158` | Confirmación de registro / guardado |
| `--color-status-error` | `#ff453a` | Bordes e indicadores de error / acción destructiva |
| `--color-status-error-text` | `#ff6961` | Texto de error y enlace destructivo sobre oscuro (WCAG AA >= 4.78:1) |

## 3. Tipografía, Espaciado y Radios
- **Display:** `SF Pro Display, system-ui, -apple-system, BlinkMacSystemFont, "Inter", sans-serif` — peso `600`, tracking negativo (`-0.28px` a `-0.374px`).
- **Body / UI:** `SF Pro Text, system-ui, -apple-system, BlinkMacSystemFont, "Inter", sans-serif` — cuerpo en **17px** (`400`, `line-height: 1.47`, tracking `-0.374px`).
- **Escalera de pesos estricta:** `300 / 400 / 600 / 700` (**nunca** usar `500`).
- **Espaciado (base 8px):** `4px` (`xxs`), `8px` (`xs`), `12px` (`sm`), `17px` (`md`), `24px` (`lg`), `32px` (`xl`), `48px` (`xxl`), `80px` (`section`).
- **Radios permitidos:** `0px` (bloques full-bleed), `8px` (`sm`: botones utilitarios e inputs), `11px` (`md`: cápsulas secundarias), `18px` (`lg`: tarjetas de formulario/panel), `9999px` (`pill`: botones primarios CTA y chips de opción).

## 4. Patrones de Componentes y Estados Obligatorios
- **Global Nav (`global-nav`):** altura `44px`, fondo `#000000`, enlaces `12px / 400`, navegación entre Formulario público y Panel Admin.
- **Sub-nav Frosted (`sub-nav-frosted`):** altura `52px`, `rgba(29, 29, 31, 0.72)` con `backdrop-filter: saturate(180%) blur(20px)`, borde inferior `1px solid rgba(255,255,255,0.12)`.
- **Botones:**
  - `button-primary`: fondo `#0066cc`, texto `#ffffff`, `rounded-full` (`pill`), padding `11px 22px`, estado activo `transform: scale(0.95)`.
  - `button-secondary-pill`: fondo transparente, borde `1px solid #2997ff`, texto `#2997ff`, `rounded-full`.
  - `button-destructive`: fondo transparente o `#ff453a/15`, borde `1px solid #ff453a`, texto `#ff453a`, `rounded-full` (siempre con confirmación previa).
- **Inputs y selects:** fondo `#2a2a2c`, texto `#ffffff`, borde `1px solid rgba(255,255,255,0.12)`, radio `8px`, altura mínima `44px`, foco `2px solid #0071e3`.
- **Estados requeridos en cada vista:** `loading` (botón deshabilitado al enviar), `empty` (tabla sin contactos registrados con CTA para registrar uno), `error` (alerta accesible `role="alert"` en `#ff453a`), `success` (confirmación clara en `#30d158`).
- **Referencia aprobada:** `c:\Users\Pirat\Programacion\Proyectos\Skill\Diseños\Apple.md`.

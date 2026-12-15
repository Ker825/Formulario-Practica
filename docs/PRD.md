# PRD — Migración de Formulario de Contactos a FastAPI

> Version: 1.0 | Status: Draft | Updated: 2026-12-14

## 1. Problema y Propuesta de Valor
El proyecto escolar original en PHP (`contactos/`) sufre de contraseñas en texto plano, vulnerabilidades XSS/CSRF, errores de precarga al editar y dependencia rígida de MySQL/XAMPP. Esta migración traslada el sistema a FastAPI con Arquitectura Hexagonal, interfaz Apple Dark Mode en Tailwind v4 y persistencia dual SQLite/MySQL lista para ejecutarse desde GitHub en cualquier computadora sin gastos de hosting.

## 2. Objetivos Medibles
- Ejecutar el sistema completo en local con SQLite en menos de 2 minutos tras `git clone`, sin instalar MySQL ni Node.js.
- Mantener compatibilidad directa con MySQL cambiando únicamente `DATABASE_URL` en `.env`.
- Cubrir el 100% de flujos CRUD y autenticación con pruebas automatizadas (`pytest`) sin vulnerabilidades de texto plano, XSS ni CSRF.

## 3. Usuarios y Restricciones
- **Visitante público:** completa y envía el formulario de contacto desde navegador móvil o escritorio.
- **Administrador:** inicia sesión, consulta contactos paginados, edita registros existentes (precargando todos los campos) y elimina contactos con confirmación.
- **Restricciones:** proyecto escolar público en GitHub; cero costos de infraestructura; Python 3.14+ con `uv`.

## 4. Alcance MVP vs. Fuera de Alcance
- **En Alcance (MVP):**
  1. Formulario público de contacto con validación en servidor y cliente, más vista de confirmación.
  2. Autenticación de administrador (login, logout por `POST`, sesiones seguras, contraseñas con Argon2, script `seed.py`).
  3. Panel de administración: listado paginado, edición completa (corrigiendo bugs de precarga y valores de `sexo`) y eliminación con pantalla de confirmación.
  4. Interfaz Apple Dark Mode (según `docs/DESIGN.md`) con Tailwind v4 precompilado.
  5. Persistencia SQLAlchemy 2.0 + Alembic compatible con SQLite (default) y MySQL.
- **Fuera de Alcance (v1):** registro público de administradores, envío real de correos SMTP, recuperación de contraseña, exportación CSV/PDF, frontend SPA separado con Vite/React y despliegue en la nube.

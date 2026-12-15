# Formulario de Contactos (FastAPI + Apple Dark Mode)

Migración del proyecto escolar en PHP a **FastAPI**, **Jinja2 (SSR)**, **Tailwind CSS v4 (Apple Dark Mode)** y **Arquitectura Hexagonal** con soporte dual **SQLite** (por defecto, cero instalación) y **MySQL**.

## Ejecutar en local tras clonar desde GitHub

No necesitas instalar Node.js ni MySQL: el CSS compilado (`app.css`) ya está incluido y SQLite viene integrado en Python.

1. **Clonar e instalar dependencias (`uv`):**
   ```bash
   git clone <url-del-repo>
   cd Formulario
   uv sync
   ```
2. **Crear archivo `.env` desde la plantilla:**
   ```bash
   cp .env.example .env
   ```
3. **Crear tablas y usuario administrador inicial:**
   ```bash
   uv run python -m formulario.seed
   ```
4. **Levantar la aplicación:**
   ```bash
   uv run python -m uvicorn formulario.main:app --reload
   ```
   - Formulario público: `http://127.0.0.1:8000/`
   - Panel de administrador: `http://127.0.0.1:8000/login`

## Conectar a MySQL (opcional)

Edita `.env` y cambia `DATABASE_URL`:
```env
DATABASE_URL=mysql+pymysql://root:@localhost:3306/datos_personales?charset=utf8mb4
```
Luego ejecuta `uv run python -m formulario.seed` para aplicar las migraciones de Alembic y crear el usuario administrador.

## Verificación y pruebas

```bash
uv run pytest -v
uv run ruff check .
uv run mypy src
```

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:000000,50:0A84FF,100:1C1C1E&height=210&section=header&text=Formulario%20de%20Contactos&fontSize=44&fontColor=FFFFFF&fontAlignY=38&desc=FastAPI%20%C2%B7%20Arquitectura%20Hexagonal%20%C2%B7%20Apple%20Dark%20Mode&descSize=16&descAlignY=60&animation=fadeIn" alt="Formulario de Contactos Banner" width="100%" />

<p>
  <strong>De un formulario escolar clásico en PHP a una aplicación web moderna, blindada y elegante en Python.</strong>
</p>

<p>
  <a href="https://www.python.org/"><img src="https://img.shields.io/badge/Python-3.14%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.14+"></a>
  <a href="https://fastapi.tiangolo.com/"><img src="https://img.shields.io/badge/FastAPI-SSR%20%2B%20Jinja2-009688?style=for-the-badge&logo=fastapi&logoColor=white" alt="FastAPI"></a>
  <a href="https://tailwindcss.com/"><img src="https://img.shields.io/badge/Tailwind%20CSS-v4%20Dark%20Mode-06B6D4?style=for-the-badge&logo=tailwindcss&logoColor=white" alt="Tailwind CSS v4"></a>
  <a href="https://www.sqlalchemy.org/"><img src="https://img.shields.io/badge/SQLAlchemy-2.0%20%2B%20Alembic-D71F00?style=for-the-badge&logo=sqlalchemy&logoColor=white" alt="SQLAlchemy 2.0"></a>
  <img src="https://img.shields.io/badge/Tests-51%20Passing-30D158?style=for-the-badge&logo=pytest&logoColor=white" alt="51 Tests Passing">
</p>

<p>
  <a href="#-despegue-en-60-segundos">Inicio Rápido</a> •
  <a href="#-lo-que-hace-especial-a-este-proyecto">Características</a> •
  <a href="#-arquitectura-hexagonal">Arquitectura</a> •
  <a href="#-mapa-de-rutas">Rutas</a> •
  <a href="#-motor-dual-sqlite--mysql">Base de Datos</a> •
  <a href="#-calidad-y-pruebas">Pruebas</a>
</p>

</div>

---

## ✨ La Historia

> Lo que comenzó como una práctica escolar en PHP evolucionó hacia una pieza de ingeniería limpia: **FastAPI** con renderizado del lado del servidor (**Jinja2**), estilos precompilados en **Tailwind CSS v4** bajo la estética **Apple Dark Mode** (`#000000` / `#1C1C1E` / `#0A84FF`), y una **Arquitectura Hexagonal** estricta donde el dominio no conoce ni de bases de datos ni de HTTP.

**Sin fricción para probarlo:** no necesitas instalar Node.js ni levantar un servidor MySQL para correrlo en tu máquina. El CSS ya viene compilado (`app.css`) y **SQLite** funciona listo desde el primer segundo.

---

## 🎯 Lo que hace especial a este proyecto

<table>
  <tr>
    <td width="50%" valign="top">
      <h3>🌑 Estética Apple Dark Mode</h3>
      <p>Interfaz diseñada con superficies elevadas, tipografía limpia, estados de foco claros y validación en tiempo real en cliente y servidor (<code>app.css</code> precompilado, cero Node.js requerido).</p>
    </td>
    <td width="50%" valign="top">
      <h3>🛡️ Seguridad de Producción</h3>
      <p>Contraseñas hasheadas con <strong>Argon2</strong>, cookies de sesión firmadas (<code>HttpOnly</code> + <code>SameSite=Lax</code>), protección <strong>CSRF</strong> en cada petición <code>POST</code> y escape automático contra XSS.</p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>🧱 Arquitectura Hexagonal Real</h3>
      <p>Separación estricta entre <strong>Dominio</strong> (entidades y <em>Value Objects</em> puros), <strong>Aplicación</strong> (casos de uso y puertos), <strong>Infraestructura</strong> y <strong>Presentación</strong>.</p>
    </td>
    <td width="50%" valign="top">
      <h3>⚡ Dual DB + Migraciones</h3>
      <p>Arranca al instante con <strong>SQLite</strong> en local y salta a <strong>MySQL</strong> (<code>pymysql</code>) cambiando una sola línea en <code>.env</code>, respaldado por migraciones versionadas con <strong>Alembic</strong>.</p>
    </td>
  </tr>
</table>

---

## 🚀 Despegue en 60 Segundos

> **Requisito único:** tener [uv](https://docs.astral.sh/uv/) y Python 3.14+ instalados.

### 1. Clona e instala dependencias
```bash
git clone https://github.com/Ker825/Formulario-Practica.git
cd Formulario-Practica
uv sync
```

### 2. Configura tu entorno local
Copia la plantilla de variables de entorno (por defecto usa SQLite en `./contactos.db`):

```bash
# Linux / macOS
cp .env.example .env

# Windows (PowerShell)
Copy-Item .env.example .env
```

> [!TIP]
> Revisa `.env` para definir tu `SECRET_KEY`, `ADMIN_USER` y `ADMIN_PASSWORD` antes de sembrar la base de datos.

### 3. Crea las tablas y el administrador inicial
```bash
uv run python -m formulario.seed
```

### 4. Enciende el servidor
```bash
uv run python -m uvicorn formulario.main:app --reload
```

Abre tu navegador y explora ambos mundos:
- 🌐 **Formulario público:** [`http://127.0.0.1:8000/`](http://127.0.0.1:8000/)
- 🔐 **Panel de administrador:** [`http://127.0.0.1:8000/login`](http://127.0.0.1:8000/login)

---

## 🏛️ Arquitectura Hexagonal

El código vive bajo `src/formulario/` siguiendo la regla de dependencias hacia adentro: **ninguna capa interna conoce los detalles técnicos de las externas**.

```mermaid
flowchart LR
    P["🖥️ Presentation<br/>FastAPI Routers · Jinja2 · Schemas"] --> A["⚙️ Application<br/>Use Cases · DTOs · Ports"]
    A --> D["💎 Domain<br/>Entities · Value Objects · Exceptions"]
    I["🔌 Infrastructure<br/>SQLAlchemy 2.0 · Alembic · Argon2 · Sessions"] -. implementa .-> A
    M["🚀 main.py<br/>Composition Root"] --> P
    M --> I
```

<details>
<summary><strong>📂 Explorar estructura completa del proyecto</strong></summary>

```text
Formulario/
├── src/formulario/
│   ├── domain/                  # Reglas de negocio puras (cero imports de frameworks)
│   │   ├── entities/            # Contacto, UsuarioAdmin
│   │   ├── value_objects/       # Nombre, Email, Telefono, Sexo, Interes, Mensaje
│   │   └── exceptions.py        # Excepciones tipadas de dominio
│   ├── application/             # Orquestación de casos de uso
│   │   ├── dto/                 # Objetos de transferencia
│   │   ├── ports/out/           # Interfaces de repositorios y hasher
│   │   └── use_cases/           # Crear, listar, obtener, actualizar, eliminar, autenticar
│   ├── infrastructure/          # Adaptadores técnicos
│   │   ├── migrations/          # Versiones de Alembic
│   │   ├── persistence/         # Modelos ORM, mappers y repositorios SQLAlchemy
│   │   ├── security/            # Argon2 hasher y cookies de sesión/CSRF
│   │   └── config.py            # Configuración tipada con pydantic-settings
│   ├── presentation/            # Capa web SSR
│   │   ├── routers/             # public.py, auth.py, admin.py
│   │   ├── static/              # css/app.css, css/input.css, js/formulario.js
│   │   └── templates/           # Vistas Jinja2 (públicas y panel admin)
│   ├── main.py                  # Composition Root de FastAPI
│   └── seed.py                  # Migración automática + creación idempotente de admin
├── tests/
│   ├── unit/                    # Pruebas de dominio y casos de uso
│   └── integration/             # Flujos web end-to-end (AC1–AC6)
├── docs/                        # Memoria técnica, arquitectura, diseño y specs
├── pyproject.toml
└── uv.lock
```

</details>

---

## 🧭 Mapa de Rutas

| Zona | Método | Ruta | Descripción |
| :--- | :---: | :--- | :--- |
| **Pública** | `GET` | `/` | Muestra el formulario de registro de contactos. |
| **Pública** | `POST` | `/contactos` | Valida, normaliza, persiste y muestra confirmación. |
| **Auth** | `GET` / `POST` | `/login` | Inicio de sesión del administrador con verificación Argon2. |
| **Auth** | `POST` | `/logout` | Cierra la sesión actual de forma segura. |
| **Admin** | `GET` | `/admin` | Lista paginada de contactos (orden descendente). |
| **Admin** | `GET` / `POST` | `/admin/{contacto_id}/editar` | Precarga y actualiza un contacto existente (protegido por CSRF). |
| **Admin** | `GET` / `POST` | `/admin/{contacto_id}/eliminar` | Confirmación y eliminación segura (protegido por CSRF). |

---

## 🗄️ Motor Dual: SQLite / MySQL

Por defecto el proyecto funciona con **SQLite**, ideal para desarrollo rápido y pruebas. Si deseas conectarlo a **MySQL** (por ejemplo, XAMPP o Laragon):

<details>
<summary><strong>🔧 Ver configuración para MySQL y variables de entorno</strong></summary>

1. Crea la base de datos en tu servidor MySQL (ej. `datos_personales` con `utf8mb4`).
2. Edita tu archivo `.env` y actualiza `DATABASE_URL`:
   ```env
   DATABASE_URL=mysql+pymysql://root:@localhost:3306/datos_personales?charset=utf8mb4
   ```
3. Ejecuta el script de inicialización para aplicar las migraciones de Alembic y crear el usuario administrador:
   ```bash
   uv run python -m formulario.seed
   ```

| Variable | Propósito | Valor por defecto en `.env.example` |
| :--- | :--- | :--- |
| `DATABASE_URL` | Cadena de conexión SQLAlchemy | `sqlite:///./contactos.db` |
| `SECRET_KEY` | Clave de firma para sesiones y CSRF | `cambia-esta-clave-secreta-local-min-32-chars` |
| `ADMIN_USER` | Usuario del administrador inicial | `admin` |
| `ADMIN_PASSWORD` | Contraseña del administrador inicial | `cambia-esta-password-local` |
| `COOKIE_SECURE` | Bandera `Secure` en cookies (usar `true` en HTTPS) | `false` |

</details>

---

## 🧪 Calidad y Pruebas

El proyecto cuenta con **51 pruebas** (unitarias de dominio, casos de uso e integración web end-to-end), además de verificación estricta de estilo y tipado estático:

```bash
# Suite completa de pruebas
uv run pytest -v

# Linter y formato
uv run ruff check .

# Verificación estática de tipos
uv run mypy src
```

---

<div align="center">
  <sub>Construido con ❤️, <strong>FastAPI</strong> y <strong>Arquitectura Hexagonal</strong> por <a href="https://github.com/Ker825">Ker825</a>.</sub>
</div>

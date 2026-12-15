---
type: spec
title: Spec — Migración del Sistema de Contactos
slug: migracion-contactos-fastapi
branch: main
timestamp: 2026-12-14T20:15:00Z
status: approved
---

# Spec — Migración del Sistema de Contactos

> WHAT and WHY only (no frameworks, SQL tables, or file paths).

## Problem & Why
El sistema actual de registro y administración de contactos fue construido como prototipo escolar con fallos críticos de seguridad (contraseñas guardadas en texto plano, salida sin escapar vulnerable a XSS y ausencia de protección CSRF) y bugs funcionales (al editar un contacto no se precargan intereses, teléfono ni mensaje; el valor de sexo es inconsistente entre creación y edición; la tabla omite una columna). Además, exige tener instalado un servidor de base de datos externo para poder ejecutarse en la escuela.

## Cost of not building it
El proyecto seguiría presentando vulnerabilidades elementales en revisión académica, perdería datos del usuario al editar un contacto y no podría clonarse y ejecutarse de forma portátil desde GitHub en una computadora sin servidor de base de datos previo.

## The cheapest alternative
Parchear el proyecto original solo en los archivos con bugs. Esto falla porque mantiene el acoplamiento entre vistas, lógica y base de datos, no resuelve la portabilidad sin servidor local y deja fuera la migración solicitada al ecosistema Python moderno con diseño oscuro consistente.

## Goals
- Permitir el registro público de contactos con validación confiable y confirmación inmediata.
- Proteger el panel administrativo (consulta, edición y eliminación) mediante autenticación con credenciales hasheadas y protección contra XSS y CSRF.
- Corregir todos los defectos de precarga y consistencia de datos del prototipo original.
- Operar en local y pruebas sin instalar servidor de base de datos externo, manteniendo compatibilidad total con MySQL mediante configuración externa.
- Presentar todas las vistas bajo el sistema visual Apple Dark Mode definido en el documento de diseño.

## Out of scope
- Registro público de nuevos administradores desde la interfaz web.
- Envío de correos electrónicos reales o notificaciones externas.
- Recuperación de contraseña por correo electrónico.
- Exportación de reportes (CSV, Excel, PDF).
- Aplicación de página única (SPA) separada en un segundo servidor.
- Despliegue automatizado en la nube o infraestructura de pago.

## Users & Context
- **Visitante público:** accede desde computadora o móvil para enviar sus datos de contacto (nombre, correo, sexo, interés, teléfono de 10 dígitos y mensaje).
- **Administrador escolar:** inicia sesión para revisar contactos registrados en bloques paginados, corregir información existente y eliminar registros previa confirmación explícita.
- **Contexto:** proyecto escolar público en GitHub que debe poder clonarse y ejecutarse localmente en pocos minutos sin costos ni instalación de herramientas adicionales.

## What the user can do
- **Visitante:** abrir el formulario público, completar sus datos y recibir confirmación visual tras el guardado exitoso o mensajes claros de error si algún campo es inválido.
- **Administrador autenticado:** iniciar sesión, cerrar sesión de forma segura, listar contactos ordenados del más reciente al más antiguo con paginación, editar cualquier contacto viendo todos sus valores actuales precargados, y eliminar un contacto pasando por una pantalla de confirmación.
- **Usuario no autenticado:** tiene bloqueado el acceso a cualquier vista de consulta, edición o eliminación administrativa y es redirigido al inicio de sesión.

## What result they get
- Una interfaz consistente en modo oscuro estilo Apple (superficies oscuras escalonadas, tipografía limpia sin sombras en tarjetas ni gradientes decorativos, único color de acento azul para acciones primarias y contraste WCAG AA) con estados claros de carga, vacío, error y éxito.
- Persistencia real y verificable de cada operación CRUD, funcionando con base de datos embebida local por defecto y compatible con MySQL sin cambios de código.

## What it must respect
- Todas las reglas de arquitectura limpia, seguridad y verificación definidas en las reglas del proyecto y el documento de diseño en modo oscuro.
- Ningún secreto, contraseña real ni archivo de base de datos local puede quedar expuesto en el repositorio público.
- La eliminación de registros debe requerir confirmación explícita por petición mutante protegida contra CSRF, nunca por enlace directo.

## How it proves it
- Ejecución completa de la suite de pruebas automatizadas cubriendo reglas de dominio, casos de uso, persistencia, autenticación, protección CSRF/XSS y flujos completos de extremo a extremo.
- Ejecución limpia del verificador de estilo y comprobador de tipos estáticos.
- Comprobación manual o automatizada del arranque local en limpio con inicialización idempotente del administrador de prueba.

## Behaviour
- **Main path:** el visitante envía el formulario válido -> el sistema guarda el contacto y muestra confirmación con el nombre escapado; el administrador inicia sesión -> ve la lista de contactos -> entra a editar (todos los campos precargados) -> guarda cambios -> o entra a eliminar -> confirma -> el contacto desaparece de la lista.
- **Edge cases:** lista vacía muestra estado vacío con enlace directo para registrar el primer contacto; nombres o mensajes con caracteres especiales HTML se renderizan como texto literal; valores de sexo normalizados consistentemente (`Hombre`, `Mujer`, `No especificado`); longitudes máximas respetadas para compatibilidad con MySQL; correos y usuarios normalizados en minúsculas.
- **Error paths:** campos obligatorios vacíos, correo mal formado o teléfono distinto de 10 dígitos devuelven mensajes claros en el formulario sin perder los valores ingresados y sin mostrar trazas internas; credenciales incorrectas muestran error genérico sin revelar si el usuario existe; intentar editar o eliminar un contacto inexistente devuelve estado de no encontrado con opción de volver a la lista; peticiones mutantes sin token CSRF válido son rechazadas.

## Acceptance criteria
- `AC1`: Given un visitante en el formulario público, When envía datos válidos (nombre obligatorio, correo válido opcional, sexo válido, interés, teléfono de 10 dígitos opcional y mensaje), Then el contacto se persiste y se muestra una vista de confirmación con los datos escapados. *Must not:* guardar registros con nombre vacío/solo espacios ni mostrar confirmación de éxito si la persistencia falla. *Verify:* prueba de integración de creación válida e inválida y prueba unitaria de Value Objects.
- `AC2`: Given un usuario no autenticado, When intenta acceder al listado, edición o eliminación de contactos, Then es redirigido al inicio de sesión sin exponer datos ni ejecutar cambios. *Must not:* permitir acceso anónimo a ninguna operación administrativa ni aceptar contraseñas almacenadas en texto plano. *Verify:* pruebas automatizadas de acceso no autenticado y verificación de hash de contraseña.
- `AC3`: Given un administrador autenticado, When consulta el listado de contactos, Then ve los registros ordenados del más reciente al más antiguo con todas las columnas alineadas (incluyendo sexo) y paginación acotada, o un estado vacío si no hay registros. *Must not:* ejecutar consultas sin límite ni renderizar HTML/JS inyectado en los campos del contacto. *Verify:* pruebas de integración de listado paginado, estado vacío y escape XSS.
- `AC4`: Given un administrador autenticado en la vista de edición de un contacto existente, When abre el formulario y modifica uno o más campos, Then todos los campos actuales (nombre, correo, sexo, intereses, teléfono y mensaje) aparecen precargados correctamente y al guardar se actualizan en persistencia. *Must not:* sobrescribir con vacío campos no modificados ni romper el emparejamiento del campo sexo. *Verify:* prueba de integración de carga del formulario de edición y actualización completa.
- `AC5`: Given un administrador autenticado que solicita eliminar un contacto, When abre la vista de confirmación y envía el formulario de confirmación con token CSRF válido, Then el contacto se elimina y se redirige al listado; si falta o falla el token CSRF, la petición es rechazada. *Must not:* eliminar contactos mediante petición GET ni aceptar POST sin protección CSRF. *Verify:* pruebas de integración de eliminación con y sin token CSRF y verificación de GET seguro.
- `AC6`: Given una copia limpia del repositorio sin servidor MySQL instalado, When se ejecuta la inicialización de base de datos y las pruebas automatizadas usando la configuración por defecto, Then la aplicación arranca y todas las pruebas pasan sobre SQLite, manteniendo compatibilidad de tipos y esquema para cambiar a MySQL vía variable de entorno. *Must not:* requerir instalación de MySQL o Node.js para ejecutar la app ni exponer secretos en el repositorio. *Verify:* ejecución de inicialización idempotente, suite `pytest`, `ruff` y `mypy` en verde.

## Points to clarify
- **suposición tomada** — Las credenciales del administrador inicial en local se crean mediante un script de inicialización usando variables de entorno con valores de desarrollo por defecto únicamente documentados en `.env.example` (nunca credenciales reales en código). *Basis:* facilita levantar el proyecto escolar en cualquier PC en 1 minuto. *Risk:* si el profesor pide múltiples usuarios o un nombre específico de admin, basta cambiar la variable de entorno antes de correr el script.
- **suposición tomada** — Solo el campo `nombre` es obligatorio al registrar un contacto (igual que en el proyecto original), mientras que `email`, `sexo`, `intereses`, `telefono` y `mensaje` son opcionales pero se validan estrictamente si el usuario los proporciona. *Basis:* fidelidad con el comportamiento del proyecto escolar original. *Risk:* si deseas hacer obligatorios `email` o `telefono`, se ajusta en los Value Objects antes de implementar.
- **decisión diferida** — Despliegue en un servidor público gratuito (Render/Koyeb) queda fuera de esta fase; primero se garantiza ejecución local impecable y compatibilidad MySQL.
- **área no formulable** — La versión exacta de MySQL/MariaDB instalada en las computadoras de la escuela (por ejemplo XAMPP) puede variar; se mantendrá SQL estándar compatible con MySQL 8+ y MariaDB 10.4+ vía SQLAlchemy.

# Resumen de archivos de la API (Django + Django REST Framework)

Este documento explica **para qué sirve cada archivo** del proyecto en forma general.

## Vista rápida (flujo)

Cuando llega una petición a la API, el recorrido típico es:

1. `manage.py` levanta el servidor/proyecto.
2. `config/settings.py` define la configuración (apps, BD, DRF, etc.).
3. `config/urls.py` recibe la ruta y la dirige a la app.
4. `biblioteca/urls.py` conecta la ruta con una vista.
5. `biblioteca/views.py` ejecuta la lógica de la petición.
6. `biblioteca/serializers.py` valida/transforma datos (JSON <-> objetos).
7. `biblioteca/models.py` define la estructura de datos y la BD.
8. Se devuelve una respuesta JSON al cliente.

---

## Raíz del proyecto

| Archivo / carpeta | Para qué sirve |
|---|---|
| `manage.py` | Punto de entrada para comandos de Django (`runserver`, `migrate`, `makemigrations`, `createsuperuser`, `test`, etc.). |
| `db.sqlite3` | Base de datos SQLite local del proyecto (se genera/actualiza con migraciones). |
| `venv/` | Entorno virtual de Python. Contiene el intérprete y las dependencias instaladas (Django, DRF, etc.) aisladas del sistema. |
| `curso/` | Material del curso en formato Markdown (módulos y guía de aprendizaje). |
| `config/` | Paquete de configuración principal del proyecto Django. |
| `biblioteca/` | App de Django donde vive la lógica de la API (modelo, serializer, vistas, rutas). |

---

## Carpeta `config/` (configuración del proyecto)

| Archivo | Para qué sirve |
|---|---|
| `config/__init__.py` | Marca la carpeta como paquete Python. Normalmente está vacío. |
| `config/settings.py` | Configuración central del proyecto: apps instaladas, middleware, base de datos, idioma/zona horaria, configuración de DRF, claves y ajustes generales. |
| `config/urls.py` | Enrutador principal (raíz). Define las URLs globales del proyecto y delega rutas a las apps (por ejemplo, `api/` -> `biblioteca.urls`). |
| `config/wsgi.py` | Punto de entrada para servidores WSGI en despliegue (modo síncrono tradicional). Lo usa el entorno de producción/servidor compatible con WSGI. |
| `config/asgi.py` | Punto de entrada para servidores ASGI (soporte async, WebSockets, etc.). Útil para despliegues modernos o funcionalidades asíncronas. |

---

## Carpeta `biblioteca/` (app de la API)

| Archivo | Para qué sirve |
|---|---|
| `biblioteca/__init__.py` | Marca la carpeta como paquete Python. |
| `biblioteca/apps.py` | Configuración de la app (`BibliotecaConfig`). Django la usa para registrar/metadatos de la app. |
| `biblioteca/models.py` | Define los modelos (tablas/estructura de datos). Ejemplo: `Libro`. Aquí se declaran campos y reglas del modelo. |
| `biblioteca/serializers.py` | Define serializers de DRF. Convierte modelos a JSON y valida datos de entrada antes de crear/actualizar. |
| `biblioteca/views.py` | Contiene la lógica de la API (endpoints). Puede tener funciones (`@api_view`) o clases (`ModelViewSet`) que manejan las peticiones. |
| `biblioteca/urls.py` | Define las rutas de la app (por ejemplo `saludo/` y el router de `libros`) y las conecta con las vistas. |
| `biblioteca/admin.py` | Registra modelos en el panel de administración de Django para gestionarlos desde `/admin/`. |
| `biblioteca/tests.py` | Archivo para pruebas automáticas de la app (tests de modelos, API, validaciones, permisos, etc.). |
| `biblioteca/migrations/` | Carpeta con el historial de migraciones (cambios de esquema de BD). |

## Carpeta `biblioteca/migrations/`

| Archivo | Para qué sirve |
|---|---|
| `biblioteca/migrations/__init__.py` | Marca la carpeta de migraciones como paquete Python. |
| `biblioteca/migrations/0001_initial.py` | Migración inicial generada por Django. Contiene las instrucciones para crear las tablas/modelos iniciales (por ejemplo, `Libro`). |

---

## Archivos clave según lo que quieras modificar

- **Agregar/editar endpoints o URLs**: `biblioteca/urls.py`, `config/urls.py`
- **Cambiar lógica de la API**: `biblioteca/views.py`
- **Cambiar formato/validación de datos JSON**: `biblioteca/serializers.py`
- **Cambiar estructura de datos (campos/tablas)**: `biblioteca/models.py` + luego `makemigrations` y `migrate`
- **Cambiar configuración global (apps, DRF, BD, idioma)**: `config/settings.py`
- **Administrar datos desde panel web**: `biblioteca/admin.py`
- **Agregar pruebas**: `biblioteca/tests.py`

## Nota importante

`venv/` y `db.sqlite3` no son "código de la API" en sí:
- `venv/` es el entorno de ejecución/dependencias.
- `db.sqlite3` es el almacenamiento local de datos.

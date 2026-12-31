# Módulo 00 - Preparación y setup

## Objetivo

Entender cómo está armado el entorno del proyecto y cómo ejecutar Django + DRF localmente.

## Qué es este proyecto

Este repositorio contiene una API de ejemplo (biblioteca) hecha con:

- **Django**: framework web y ORM
- **Django REST Framework (DRF)**: toolkit para construir APIs REST

## Estructura mínima

- `config/settings.py`: configuración global (apps instaladas, BD, DRF)
- `config/urls.py`: rutas raíz del proyecto
- `biblioteca/`: app con la lógica de la API
- `manage.py`: punto de entrada para comandos Django

## Entorno virtual

El entorno virtual está en `venv/`. En Windows (este proyecto) los ejecutables están en `venv\bin\`.

Comandos útiles:

```powershell
# Ver versión de Python del entorno
.\venv\bin\python.exe --version

# Ver paquetes instalados
.\venv\bin\python.exe -m pip list
```

## Instalación de dependencias (referencia)

Si tuvieras que instalar desde cero:

```powershell
.\venv\bin\python.exe -m pip install django djangorestframework
```

## Configuración clave en `config/settings.py`

DRF y la app local deben estar en `INSTALLED_APPS`:

```python
INSTALLED_APPS = [
    # ...
    'rest_framework',
    'biblioteca',
]
```

También agregamos una configuración base de DRF:

```python
REST_FRAMEWORK = {
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.AllowAny',
    ],
}
```

> En módulos posteriores cambiaremos permisos para proteger la API.

## Migraciones y base de datos

Django usa migraciones para crear/actualizar tablas.

```powershell
.\venv\bin\python.exe manage.py makemigrations
.\venv\bin\python.exe manage.py migrate
```

## Levantar el servidor

```powershell
.\venv\bin\python.exe manage.py runserver
```

Abre: `http://127.0.0.1:8000/api/saludo/`

## Comprobación rápida

```powershell
.\venv\bin\python.exe manage.py check
```

Si ves `System check identified no issues`, el proyecto está sano.

## Errores comunes

- **`ModuleNotFoundError: No module named rest_framework`**: instalaste paquetes fuera del `venv` o estás usando otro Python.
- **Puerto ocupado (8000)**: ejecuta `manage.py runserver 8001`.
- **Cambiaste modelos y falla la BD**: crea y aplica migraciones.

## Ejercicio

1. Ejecuta `manage.py check`.
2. Levanta el servidor y abre `/api/saludo/`.
3. Recorre `config/settings.py` y localiza dónde se registran `rest_framework` y `biblioteca`.

## Criterio de completado

- El servidor inicia sin errores.
- Puedes abrir la API en el navegador.

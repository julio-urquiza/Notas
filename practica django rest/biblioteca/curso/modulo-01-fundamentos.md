# Módulo 01 - Fundamentos REST y primer endpoint

## Objetivo

Entender qué es una API REST y crear/leer un endpoint simple con Django REST Framework.

## Conceptos clave

### ¿Qué es una API?

Una API es una interfaz para que un cliente (frontend, app móvil, otro servicio) se comunique con tu backend.

### ¿Qué significa REST?

REST es un estilo de arquitectura que usa recursos y métodos HTTP:

- `GET` -> leer datos
- `POST` -> crear
- `PUT` / `PATCH` -> actualizar
- `DELETE` -> eliminar

### JSON

Es el formato más común para enviar y recibir datos en APIs.

Ejemplo:

```json
{
  "mensaje": "Hola",
  "ok": true
}
```

## Tu primer endpoint (código real del proyecto)

Archivo: `biblioteca/views.py`

```python
from rest_framework.decorators import api_view
from rest_framework.response import Response

@api_view(["GET"])
def saludo(request):
    return Response({
        "mensaje": "Hola, esta es tu primera API con Django REST Framework",
        "ok": True,
    })
```

### ¿Qué hace cada parte?

- `@api_view(["GET"])`: limita el endpoint a GET.
- `request`: objeto con datos de la petición.
- `Response(...)`: devuelve una respuesta JSON.

## Cómo se conecta la URL

Archivo: `biblioteca/urls.py`

```python
from django.urls import path
from .views import saludo

urlpatterns = [
    path("saludo/", saludo, name="saludo"),
]
```

Archivo: `config/urls.py`

```python
path('api/', include('biblioteca.urls')),
```

Resultado final: `GET /api/saludo/`

## Probar el endpoint

Con el servidor corriendo:

- Navegador: `http://127.0.0.1:8000/api/saludo/`
- PowerShell:

```powershell
Invoke-RestMethod http://127.0.0.1:8000/api/saludo/
```

## La interfaz navegable de DRF

DRF muestra una página HTML para explorar la API. Es útil para aprender porque:

- muestra la respuesta JSON
- muestra métodos permitidos
- permite probar endpoints desde el navegador

## Ejercicio

1. Cambia el mensaje del saludo.
2. Agrega un campo nuevo en la respuesta (ej. `"version": 1`).
3. Crea un segundo endpoint `GET /api/ping/` que responda `{ "pong": true }`.

Pista para el ejercicio 3:

- agrega la función en `views.py`
- importa y registra la ruta en `biblioteca/urls.py`

## Errores comunes

- **404 Not Found**: la ruta no está registrada o el prefijo `/api/` falta.
- **405 Method Not Allowed**: estás usando un método no permitido por `@api_view`.
- **Cambios no se ven**: el servidor no recargó por un error de sintaxis (mira la consola).

## Criterio de completado

- `/api/saludo/` responde JSON correctamente.
- Entiendes el flujo URL -> vista -> respuesta.

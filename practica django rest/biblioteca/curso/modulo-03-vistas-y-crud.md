# Módulo 03 - Vistas, routers y CRUD

## Objetivo

Construir un CRUD completo de `Libro` usando `ModelViewSet` y `DefaultRouter`.

## ¿Qué es una vista en DRF?

Una vista recibe la petición HTTP, ejecuta lógica (consultar BD, validar datos, etc.) y devuelve una respuesta.

DRF ofrece varias capas:

- funciones con `@api_view` (simples)
- `APIView` (más control)
- *Generic views* (patrones comunes)
- *ViewSets* (agrupan varias acciones en una sola clase)

## `ModelViewSet` (código real)

Archivo: `biblioteca/views.py`

```python
from rest_framework import viewsets
from .models import Libro
from .serializers import LibroSerializer

class LibroViewSet(viewsets.ModelViewSet):
    queryset = Libro.objects.all()
    serializer_class = LibroSerializer
```

Con solo eso, DRF genera estas acciones:

- `list`   -> `GET /api/libros/`
- `create` -> `POST /api/libros/`
- `retrieve` -> `GET /api/libros/{id}/`
- `update` -> `PUT /api/libros/{id}/`
- `partial_update` -> `PATCH /api/libros/{id}/`
- `destroy` -> `DELETE /api/libros/{id}/`

## Router (código real)

Archivo: `biblioteca/urls.py`

```python
from rest_framework.routers import DefaultRouter
from .views import LibroViewSet

router = DefaultRouter()
router.register(r"libros", LibroViewSet, basename="libro")

urlpatterns = [
    path("saludo/", saludo, name="saludo"),
    path("", include(router.urls)),
]
```

El router crea automáticamente las rutas del ViewSet.

## Probar el CRUD

Levanta el servidor y usa el navegador en `http://127.0.0.1:8000/api/libros/`.

### Crear (POST)

```powershell
Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8000/api/libros/ -ContentType "application/json" -Body '{
  "titulo": "Clean Code",
  "autor": "Robert C. Martin",
  "paginas": 464,
  "publicado": true
}'
```

### Listar (GET)

```powershell
Invoke-RestMethod http://127.0.0.1:8000/api/libros/
```

### Obtener uno (GET)

```powershell
Invoke-RestMethod http://127.0.0.1:8000/api/libros/1/
```

### Actualizar parcial (PATCH)

```powershell
Invoke-RestMethod -Method Patch -Uri http://127.0.0.1:8000/api/libros/1/ -ContentType "application/json" -Body '{
  "paginas": 500
}'
```

### Borrar (DELETE)

```powershell
Invoke-RestMethod -Method Delete -Uri http://127.0.0.1:8000/api/libros/1/
```

## Códigos de estado HTTP (lo básico)

- `200 OK`: lectura/actualización exitosa
- `201 Created`: recurso creado
- `204 No Content`: borrado exitoso
- `400 Bad Request`: datos inválidos
- `404 Not Found`: recurso no existe

## Ejercicio

1. Crea 3 libros por API.
2. Lista los libros y verifica el orden (el modelo usa `ordering = ["-creado_en"]`).
3. Actualiza uno con `PATCH`.
4. Elimina uno y confirma que ya no aparece.

## Reto

Agrega un endpoint extra al ViewSet (acción personalizada) como `/api/libros/publicados/`.

Pista:

```python
from rest_framework.decorators import action
from rest_framework.response import Response

@action(detail=False, methods=["get"])
def publicados(self, request):
    qs = self.get_queryset().filter(publicado=True)
    serializer = self.get_serializer(qs, many=True)
    return Response(serializer.data)
```

## Criterio de completado

- Puedes crear, listar, ver, editar y borrar libros desde la API.
- Entiendes qué rutas genera el router automáticamente.

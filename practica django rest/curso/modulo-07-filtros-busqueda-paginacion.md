# Módulo 07 - Filtros, búsqueda y paginación

## Objetivo

Hacer que la API sea más útil cuando hay muchos datos: filtrar, buscar, ordenar y paginar.

## Por qué importa

Sin filtros ni paginación:
- la API devuelve demasiados datos
- el frontend tarda más
- se complica encontrar información

## 1) Filtrado básico por query params (manual)

Ejemplo simple en una vista:

```python
def get_queryset(self):
    queryset = Libro.objects.all()
    publicado = self.request.query_params.get("publicado")
    if publicado is not None:
        queryset = queryset.filter(publicado=publicado.lower() == "true")
    return queryset
```

Uso:

`GET /api/libros/?publicado=true`

## 2) Filtros y búsqueda integrados de DRF

DRF trae filtros útiles:

- `SearchFilter` (búsqueda por texto)
- `OrderingFilter` (ordenamiento)

Configura en el ViewSet (`biblioteca/views.py`):

```python
from rest_framework import filters, viewsets

class LibroViewSet(viewsets.ModelViewSet):
    queryset = Libro.objects.all()
    serializer_class = LibroSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["titulo", "autor"]
    ordering_fields = ["creado_en", "paginas", "titulo"]
    ordering = ["-creado_en"]
```

Ejemplos:

- `GET /api/libros/?search=django`
- `GET /api/libros/?ordering=paginas`
- `GET /api/libros/?ordering=-paginas`

## 3) Filtros por campos exactos (django-filter)

Para filtros tipo `?autor=Ana&publicado=true` de forma declarativa, se usa `django-filter`.

Instalación:

```powershell
.\venv\bin\python.exe -m pip install django-filter
```

En `settings.py`:

```python
INSTALLED_APPS = [
    # ...
    'django_filters',
]

REST_FRAMEWORK = {
    # ...
    'DEFAULT_FILTER_BACKENDS': [
        'django_filters.rest_framework.DjangoFilterBackend',
    ],
}
```

En el ViewSet:

```python
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters

class LibroViewSet(viewsets.ModelViewSet):
    queryset = Libro.objects.all()
    serializer_class = LibroSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ["publicado", "autor"]
    search_fields = ["titulo", "autor"]
    ordering_fields = ["paginas", "creado_en"]
```

## 4) Paginación

La paginación divide resultados en páginas.

Configuración global (ejemplo en `settings.py`):

```python
REST_FRAMEWORK = {
    # ...
    'DEFAULT_PAGINATION_CLASS': 'rest_framework.pagination.PageNumberPagination',
    'PAGE_SIZE': 5,
}
```

Respuesta típica:

```json
{
  "count": 12,
  "next": "http://127.0.0.1:8000/api/libros/?page=2",
  "previous": null,
  "results": [ ... ]
}
```

Uso:

- `GET /api/libros/?page=1`
- `GET /api/libros/?page=2`

## Buenas prácticas

- Define qué campos se pueden ordenar/buscar (no todos por defecto).
- Pagina siempre los listados grandes.
- Documenta los query params para el frontend.

## Ejercicio

1. Agrega `SearchFilter` y `OrderingFilter` al `LibroViewSet`.
2. Prueba búsqueda por título.
3. Prueba ordenamiento por `paginas` ascendente y descendente.
4. Activa paginación con `PAGE_SIZE = 2` y prueba `?page=1` y `?page=2`.

## Reto

Combina búsqueda + orden + paginación en una sola consulta.

Ejemplo:

`GET /api/libros/?search=python&ordering=-creado_en&page=1`

## Criterio de completado

- La API soporta búsqueda y ordenamiento.
- La respuesta de listado está paginada.

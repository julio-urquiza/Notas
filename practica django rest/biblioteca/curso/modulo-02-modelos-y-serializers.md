# Módulo 02 - Modelos y serializers

## Objetivo

Aprender a modelar datos con Django y convertirlos a JSON (y viceversa) con serializers de DRF.

## El problema que resuelve un serializer

La base de datos guarda objetos Python/modelos Django. La API habla JSON.

Un **serializer**:
- convierte un modelo a JSON (salida)
- valida datos JSON de entrada
- crea/actualiza objetos en la BD

## Modelo `Libro` (código real)

Archivo: `biblioteca/models.py`

```python
from django.db import models

class Libro(models.Model):
    titulo = models.CharField(max_length=200)
    autor = models.CharField(max_length=120)
    paginas = models.PositiveIntegerField()
    publicado = models.BooleanField(default=True)
    creado_en = models.DateTimeField(auto_now_add=True)
```

### Campos importantes

- `CharField`: texto con longitud máxima
- `PositiveIntegerField`: entero >= 0
- `BooleanField`: verdadero/falso
- `auto_now_add=True`: se asigna automáticamente al crear

## Migraciones

Cuando creas o cambias modelos, debes generar y aplicar migraciones:

```powershell
.\venv\bin\python.exe manage.py makemigrations
.\venv\bin\python.exe manage.py migrate
```

Esto crea la tabla en la base de datos.

## Serializer `LibroSerializer` (código real)

Archivo: `biblioteca/serializers.py`

```python
from rest_framework import serializers
from .models import Libro

class LibroSerializer(serializers.ModelSerializer):
    class Meta:
        model = Libro
        fields = ["id", "titulo", "autor", "paginas", "publicado", "creado_en"]
        read_only_fields = ["id", "creado_en"]
```

### Qué hace `ModelSerializer`

- inspecciona el modelo
- genera campos automáticamente
- implementa `create()` y `update()` por defecto

### `fields` y `read_only_fields`

- `fields`: define qué campos expone la API
- `read_only_fields`: campos que el cliente no puede enviar para modificar

## Validación básica

En el serializer ya hay validaciones simples:

```python
def validate_paginas(self, value):
    if value < 1:
        raise serializers.ValidationError("El libro debe tener al menos 1 página.")
    return value
```

DRF ejecuta validaciones antes de guardar. Si falla, responde con `400 Bad Request` y detalles por campo.

## Probar desde el shell de Django (opcional pero recomendado)

```powershell
.\venv\bin\python.exe manage.py shell
```

Ejemplo dentro del shell:

```python
from biblioteca.models import Libro
from biblioteca.serializers import LibroSerializer

libro = Libro.objects.create(titulo="Django 101", autor="Ana", paginas=200)
serializer = LibroSerializer(libro)
print(serializer.data)
```

## Ejercicio

1. Agrega un campo `isbn` al modelo (opcional o requerido, tú decides).
2. Crea y aplica migraciones.
3. Agrega `isbn` al serializer.
4. Prueba crear un libro con y sin `isbn` desde la API.

## Errores comunes

- **Olvidaste migrar**: aparece error de tabla/columna inexistente.
- **Campo en serializer pero no en modelo**: error al iniciar o al serializar.
- **Validación mal ubicada**: usa `validate_<campo>` para validaciones de un solo campo.

## Criterio de completado

- Entiendes la diferencia entre modelo y serializer.
- Puedes explicar qué pasa cuando un dato no pasa la validación.

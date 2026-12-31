# Módulo 04 - Validaciones y manejo de errores

## Objetivo

Validar datos de entrada correctamente y entender cómo responde DRF ante errores.

## Tipos de validación en DRF

### 1. Validación por tipo/campo (automática)

Viene del modelo/serializer:
- `max_length`
- campo requerido
- tipo incorrecto (ej. string en un entero)

### 2. Validación de un campo (`validate_<campo>`)

Útil para reglas específicas de un solo atributo.

Ejemplo real en `biblioteca/serializers.py`:

```python
def validate_paginas(self, value):
    if value < 1:
        raise serializers.ValidationError("El libro debe tener al menos 1 página.")
    return value
```

### 3. Validación a nivel de objeto (`validate`)

Útil cuando la regla depende de varios campos.

Ejemplo (para agregar):

```python
def validate(self, attrs):
    titulo = attrs.get("titulo", "")
    autor = attrs.get("autor", "")
    if titulo.strip().lower() == autor.strip().lower():
        raise serializers.ValidationError(
            "El título y el autor no deberían ser iguales."
        )
    return attrs
```

## ¿Qué pasa cuando hay un error?

Si la validación falla, DRF suele responder:
- Código HTTP: `400 Bad Request`
- Cuerpo JSON con errores por campo

Ejemplo de respuesta:

```json
{
  "paginas": [
    "El libro debe tener al menos 1 página."
  ]
}
```

## Errores comunes en APIs (y qué significan)

- `400 Bad Request`: datos inválidos o faltantes
- `401 Unauthorized`: no autenticado
- `403 Forbidden`: autenticado pero sin permiso
- `404 Not Found`: recurso no existe
- `405 Method Not Allowed`: método HTTP no soportado en esa ruta
- `500 Internal Server Error`: error no controlado en el servidor

## Buenas prácticas

- Valida en el serializer (no solo en el frontend)
- Mensajes de error claros y específicos
- No expongas trazas internas al cliente en producción
- Usa códigos HTTP coherentes

## Probando validaciones

Intenta crear un libro inválido:

```powershell
Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8000/api/libros/ -ContentType "application/json" -Body '{
  "titulo": "   ",
  "autor": "Autor Demo",
  "paginas": 0,
  "publicado": true
}'
```

Deberías recibir un `400` con detalles.

> Nota: en PowerShell, `Invoke-RestMethod` lanza excepción en respuestas 4xx/5xx; para inspeccionar la respuesta puedes usar `Invoke-WebRequest` o manejar el error.

## Ejercicio

1. Agrega validación para que `autor` tenga al menos 3 caracteres.
2. Agrega una validación de objeto (`validate`) con una regla propia.
3. Prueba 2 casos inválidos y 1 caso válido.

## Reto

Personaliza mensajes de error para campos requeridos usando `extra_kwargs` en `Meta`.

Pista:

```python
extra_kwargs = {
    "titulo": {"error_messages": {"required": "El título es obligatorio."}}
}
```

## Criterio de completado

- Puedes explicar la diferencia entre validación por campo y por objeto.
- La API devuelve errores 400 claros cuando los datos son inválidos.

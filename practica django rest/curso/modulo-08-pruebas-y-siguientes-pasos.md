# Módulo 08 - Pruebas y próximos pasos

## Objetivo

Aprender a probar tu API automáticamente y definir un camino para seguir mejorando el proyecto.

## Por qué hacer pruebas

Las pruebas te ayudan a:
- detectar errores rápido
- refactorizar con confianza
- documentar el comportamiento esperado de la API

## Tipos de pruebas (visión simple)

- **Unitarias**: prueban una pieza pequeña (ej. validación del serializer)
- **Integración/API**: prueban endpoints completos (request/response/BD)

## Herramienta de DRF: `APITestCase`

DRF incluye utilidades para probar APIs de forma sencilla.

Ejemplo de archivo: `biblioteca/tests.py`

```python
from rest_framework import status
from rest_framework.test import APITestCase
from django.urls import reverse

from .models import Libro


class LibroAPITests(APITestCase):
    def test_crear_libro(self):
        url = "/api/libros/"
        data = {
            "titulo": "Prueba",
            "autor": "Tester",
            "paginas": 100,
            "publicado": True,
        }
        response = self.client.post(url, data, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Libro.objects.count(), 1)

    def test_listar_libros(self):
        Libro.objects.create(titulo="A", autor="X", paginas=10, publicado=True)
        response = self.client.get("/api/libros/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
```

## Ejecutar pruebas

```powershell
.\venv\bin\python.exe manage.py test
```

## Qué conviene probar en este proyecto

- Crear libro válido (201)
- Crear libro inválido (400)
- Listar libros (200)
- Obtener libro inexistente (404)
- Reglas de permisos (401/403 según caso)

## Checklist antes de seguir creciendo

- [ ] Endpoints principales probados
- [ ] Validaciones cubiertas
- [ ] Permisos definidos
- [ ] Paginación activada para listados
- [ ] Configuración sensible fuera del código (variables de entorno)
- [ ] `DEBUG=False` en producción
- [ ] `ALLOWED_HOSTS` configurado en producción

## Próximos pasos recomendados

1. **Relaciones reales**: separar `Autor` en su propia tabla (Módulo 5)
2. **Autenticación JWT**: usar `djangorestframework-simplejwt` si necesitas login para frontend/mobile
3. **Documentación automática**: agregar OpenAPI/Swagger (por ejemplo con `drf-spectacular`)
4. **Paginación/filtros avanzados**: filtros por rango de fechas/páginas
5. **Deploy**: preparar variables de entorno, static files y servidor WSGI/ASGI

## Ejercicio final (mini proyecto)

Extiende la API con una de estas opciones:

- **Opción A (tareas):** crea una app `tareas` con modelo `Tarea` (titulo, completada, fecha_limite)
- **Opción B (biblioteca):** implementa el modelo `Autor` y relación con `Libro`
- **Opción C (calidad):** escribe 5 tests para el CRUD de `Libro`

## Criterio de completado

- Puedes ejecutar tests localmente.
- Sabes qué mejorar después del CRUD básico.
- Tienes una base funcional para construir una API más completa.

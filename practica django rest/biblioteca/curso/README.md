# Curso: Django REST Framework (API de Biblioteca)

Este curso está en formato de módulos (`.md`) y usa el proyecto que ya tienes en esta carpeta como base práctica.

## Cómo usar este curso

1. Lee los módulos en orden.
2. Ejecuta el proyecto y prueba cada endpoint.
3. Haz los ejercicios al final de cada módulo.
4. Marca tu progreso en la checklist.

## Requisitos

- Python 3.12+ (ya disponible en este entorno)
- Entorno virtual creado en `venv/`
- Dependencias instaladas: `django`, `djangorestframework`

## Ejecutar el proyecto

```powershell
.\venv\bin\python.exe manage.py runserver
```

Servidor local: `http://127.0.0.1:8000/`

## Estructura del proyecto

```text
.
├── config/                 # Configuración del proyecto Django
│   ├── settings.py
│   └── urls.py
├── biblioteca/             # App de ejemplo del curso
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
├── curso/                  # Módulos del curso (este material)
├── manage.py
└── db.sqlite3
```

## Índice de módulos

- [Módulo 00 - Preparación y setup](modulo-00-preparacion.md)
- [Módulo 01 - Fundamentos REST y primer endpoint](modulo-01-fundamentos.md)
- [Módulo 02 - Modelos y serializers](modulo-02-modelos-y-serializers.md)
- [Módulo 03 - Vistas, routers y CRUD](modulo-03-vistas-y-crud.md)
- [Módulo 04 - Validaciones y manejo de errores](modulo-04-validaciones-y-errores.md)
- [Módulo 05 - Relaciones entre modelos](modulo-05-relaciones.md)
- [Módulo 06 - Autenticación y permisos](modulo-06-autenticacion-y-permisos.md)
- [Módulo 07 - Filtros, búsqueda y paginación](modulo-07-filtros-busqueda-paginacion.md)
- [Módulo 08 - Pruebas y próximos pasos](modulo-08-pruebas-y-siguientes-pasos.md)

## Recursos adicionales

- [Guía: cómo inicializar y ejecutar este proyecto](como-inicializar-el-proyecto.md)
- [Resumen: para qué sirve cada archivo de la API](resumen-archivos-api.md)

## Checklist de progreso

- [ ] Módulo 00 completado
- [ ] Módulo 01 completado
- [ ] Módulo 02 completado
- [ ] Módulo 03 completado
- [ ] Módulo 04 completado
- [ ] Módulo 05 completado
- [ ] Módulo 06 completado
- [ ] Módulo 07 completado
- [ ] Módulo 08 completado

## Convenciones del curso

- Los comandos están pensados para PowerShell en Windows.
- Las rutas de API usan el prefijo `/api/`.
- El ejemplo principal es el recurso `Libro`.

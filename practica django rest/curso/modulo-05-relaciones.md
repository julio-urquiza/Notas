# Módulo 05 - Relaciones entre modelos

## Objetivo

Modelar relaciones entre tablas (por ejemplo `Autor` y `Libro`) y exponerlas correctamente en la API.

## Por qué usar relaciones

Hasta ahora `autor` es un texto dentro de `Libro`. Eso funciona para empezar, pero si quieres guardar más datos del autor (bio, país, etc.), conviene una tabla separada.

## Ejemplo de diseño

- Un `Autor` puede tener muchos `Libro`s
- Un `Libro` pertenece a un `Autor`

Esto es una relación **uno a muchos** (`ForeignKey`).

## Cambio propuesto en modelos

```python
class Autor(models.Model):
    nombre = models.CharField(max_length=120)
    pais = models.CharField(max_length=80, blank=True)

    def __str__(self):
        return self.nombre


class Libro(models.Model):
    titulo = models.CharField(max_length=200)
    autor = models.ForeignKey(Autor, on_delete=models.CASCADE, related_name="libros")
    paginas = models.PositiveIntegerField()
    publicado = models.BooleanField(default=True)
    creado_en = models.DateTimeField(auto_now_add=True)
```

## Migraciones (importante)

Después de cambiar modelos:

```powershell
.\venv\bin\python.exe manage.py makemigrations
.\venv\bin\python.exe manage.py migrate
```

Si ya tienes datos, puede requerir una migración en varios pasos (campo nullable temporal, poblar datos, volver a requerido).

## Serializers con relaciones

### Opción A (simple): usar ID del autor

```python
class LibroSerializer(serializers.ModelSerializer):
    class Meta:
        model = Libro
        fields = ["id", "titulo", "autor", "paginas", "publicado", "creado_en"]
```

En este caso, `autor` será un número (ID).

### Opción B: mostrar datos anidados del autor

```python
class AutorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Autor
        fields = ["id", "nombre", "pais"]


class LibroSerializer(serializers.ModelSerializer):
    autor = AutorSerializer(read_only=True)
    autor_id = serializers.PrimaryKeyRelatedField(
        queryset=Autor.objects.all(), source="autor", write_only=True
    )

    class Meta:
        model = Libro
        fields = ["id", "titulo", "autor", "autor_id", "paginas", "publicado", "creado_en"]
```

Esto permite:
- responder el autor anidado (lectura)
- recibir `autor_id` al crear/editar (escritura)

## Endpoints recomendados

- `/api/autores/`
- `/api/libros/`

Puedes crear un `AutorViewSet` igual que el de libros.

## Ejercicio

1. Crea el modelo `Autor`.
2. Cambia `Libro.autor` a `ForeignKey`.
3. Crea serializers y viewsets para ambos.
4. Registra rutas en `urls.py`.
5. Crea un autor y luego un libro asociado.

## Errores comunes

- **Migración conflictiva por datos existentes**: planifica la migración en pasos.
- **Error de integridad al borrar autor**: define bien `on_delete`.
- **Anidado de solo lectura**: si anidas el objeto, normalmente necesitas un campo separado para escribir el ID.

## Criterio de completado

- Puedes crear autores y libros relacionados.
- La API representa la relación de forma clara (ID o anidado).

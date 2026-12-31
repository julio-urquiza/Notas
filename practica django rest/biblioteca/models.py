from django.db import models


class Libro(models.Model):
    titulo = models.CharField(max_length=200)
    autor = models.CharField(max_length=120)
    paginas = models.PositiveIntegerField()
    publicado = models.BooleanField(default=True)
    creado_en = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-creado_en"]
        verbose_name = "libro"
        verbose_name_plural = "libros"

    def __str__(self):
        return f"{self.titulo} ({self.autor})"

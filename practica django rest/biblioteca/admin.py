from django.contrib import admin

from .models import Libro


@admin.register(Libro)
class LibroAdmin(admin.ModelAdmin):
    list_display = ("id", "titulo", "autor", "paginas", "publicado", "creado_en")
    list_filter = ("publicado",)
    search_fields = ("titulo", "autor")

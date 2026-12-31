from rest_framework import serializers

from .models import Libro


class LibroSerializer(serializers.ModelSerializer):
    class Meta:
        model = Libro
        fields = ["id", "titulo", "autor", "paginas", "publicado", "creado_en"]
        read_only_fields = ["id", "creado_en"]

    def validate_paginas(self, value):
        """Ejemplo de validación personalizada (ver Módulo 4)."""
        if value < 1:
            raise serializers.ValidationError("El libro debe tener al menos 1 página.")
        return value

    def validate_titulo(self, value):
        """Ejemplo: normalizamos espacios y evitamos títulos vacíos."""
        titulo_limpio = value.strip()
        if not titulo_limpio:
            raise serializers.ValidationError("El título no puede estar vacío.")
        return titulo_limpio

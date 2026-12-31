from rest_framework import viewsets
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Libro
from .serializers import LibroSerializer


@api_view(["GET"])
def saludo(request):
    """Endpoint simple para el Módulo 1."""
    return Response(
        {
            "mensaje": "Hola, esta es tu primera API con Django REST Framework",
            "ok": True,
        }
    )


class LibroViewSet(viewsets.ModelViewSet):
    """
    ViewSet que genera automáticamente el CRUD de Libro:
    - list:   GET    /api/libros/
    - create: POST   /api/libros/
    - read:   GET    /api/libros/{id}/
    - update: PUT    /api/libros/{id}/
    - partial PATCH  /api/libros/{id}/
    - delete: DELETE /api/libros/{id}/
    """

    queryset = Libro.objects.all()
    serializer_class = LibroSerializer

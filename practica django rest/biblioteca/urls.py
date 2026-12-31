from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import LibroViewSet, saludo

router = DefaultRouter()
router.register(r"libros", LibroViewSet, basename="libro")

urlpatterns = [
    path("saludo/", saludo, name="saludo"),
    path("", include(router.urls)),
]

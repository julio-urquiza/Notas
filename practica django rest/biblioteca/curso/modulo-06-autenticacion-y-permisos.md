# Módulo 06 - Autenticación y permisos

## Objetivo

Proteger la API para que solo usuarios autorizados puedan realizar ciertas acciones.

## Conceptos

- **Autenticación**: ¿quién eres? (identidad)
- **Permiso**: ¿qué puedes hacer? (autorización)

Puedes estar autenticado pero no tener permiso para una acción.

## Estado actual del proyecto

En `config/settings.py` tenemos:

```python
REST_FRAMEWORK = {
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.AllowAny',
    ],
}
```

Esto significa que cualquiera puede usar la API (útil para aprender al inicio).

## Paso 1: Crear un superusuario

```powershell
.\venv\bin\python.exe manage.py createsuperuser
```

Luego entra a `http://127.0.0.1:8000/admin/` para confirmar que funciona.

## Paso 2: Cambiar permisos globales

Ejemplo: exigir autenticación para toda la API.

```python
REST_FRAMEWORK = {
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.IsAuthenticated',
    ],
}
```

Efecto: `/api/libros/` pedirá credenciales.

## Permisos comunes en DRF

- `AllowAny`: acceso público
- `IsAuthenticated`: solo usuarios autenticados
- `IsAuthenticatedOrReadOnly`: lectura pública, escritura autenticada
- `IsAdminUser`: solo admins (`is_staff=True`)

## Paso 3: Permisos por vista (recomendado para empezar)

En lugar de bloquear toda la API, puedes configurar permisos en el ViewSet.

Archivo: `biblioteca/views.py`

```python
from rest_framework.permissions import IsAuthenticatedOrReadOnly

class LibroViewSet(viewsets.ModelViewSet):
    queryset = Libro.objects.all()
    serializer_class = LibroSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
```

Con esto:
- `GET` funciona sin login
- `POST/PUT/PATCH/DELETE` requieren usuario autenticado

## Autenticación para la interfaz navegable (sesión)

Para usar login/logout en la API navegable de DRF, agrega:

En `config/urls.py`:

```python
path('api-auth/', include('rest_framework.urls')),
```

Luego visita un endpoint en el navegador y usa el botón de login.

## Autenticación por token (para clientes API)

### 1. Instalar app de tokens de DRF

En `config/settings.py`:

```python
INSTALLED_APPS = [
    # ...
    'rest_framework',
    'rest_framework.authtoken',
    'biblioteca',
]
```

Y configura:

```python
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework.authentication.SessionAuthentication',
        'rest_framework.authentication.TokenAuthentication',
    ],
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.IsAuthenticatedOrReadOnly',
    ],
}
```

Aplica migraciones:

```powershell
.\venv\bin\python.exe manage.py migrate
```

### 2. Obtener token

Agrega una ruta en `config/urls.py`:

```python
from rest_framework.authtoken.views import obtain_auth_token

urlpatterns = [
    # ...
    path('api/token/', obtain_auth_token),
]
```

Pide un token (ejemplo):

```powershell
Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8000/api/token/ -Body @{
  username = "tu_usuario"
  password = "tu_password"
}
```

### 3. Usar token en peticiones

Header:

```text
Authorization: Token TU_TOKEN_AQUI
```

Ejemplo con PowerShell:

```powershell
Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8000/api/libros/ `
  -Headers @{ Authorization = "Token TU_TOKEN_AQUI" } `
  -ContentType "application/json" `
  -Body '{"titulo":"Nuevo","autor":"Ana","paginas":120,"publicado":true}'
```

## Ejercicio

1. Crea un superusuario.
2. Configura `IsAuthenticatedOrReadOnly` en `LibroViewSet`.
3. Comprueba que `GET /api/libros/` funciona sin login.
4. Comprueba que `POST /api/libros/` falla sin autenticación.

## Reto

Crea un permiso personalizado para que solo el admin pueda borrar libros.

Pista: crea una clase que herede de `BasePermission` y úsala en `get_permissions()` o `permission_classes`.

## Criterio de completado

- Entiendes la diferencia entre autenticación y permisos.
- La API permite lectura pública y bloquea escritura sin usuario (según la configuración elegida).

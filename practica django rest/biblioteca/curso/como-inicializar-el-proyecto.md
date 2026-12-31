# Cómo inicializar y ejecutar este proyecto (Django + DRF)

Esta guía explica cómo **levantar el proyecto que ya está creado** en esta carpeta y, opcionalmente, cómo recrearlo desde cero.

> Proyecto: API de biblioteca con Django + Django REST Framework  
> Carpeta del proyecto: `practica django rest`

---

## 1) Requisitos

- Python 3.12+ instalado (el proyecto fue probado con Python 3.12)
- PowerShell (Windows)
- Pip disponible

Comprobación rápida:

```powershell
python --version
```

---

## 2) Inicializar el proyecto existente (recomendado)

### 2.1 Abrir la carpeta del proyecto

En PowerShell:

```powershell
cd "C:\Users\Julio Cesar Urquiza\Desktop\practica django rest"
```

### 2.2 Usar el entorno virtual

Este proyecto ya incluye un entorno virtual en `venv/`.

Puedes usarlo de dos formas:

#### Opción A (directa, sin activar)

Ejecuta los comandos usando el Python del entorno:

```powershell
.\venv\bin\python.exe --version
```

#### Opción B (activar el entorno)

```powershell
.\venv\bin\Activate.ps1
```

Si PowerShell bloquea scripts, habilita la ejecución para tu usuario (una sola vez):

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

Luego vuelve a intentar activar:

```powershell
.\venv\bin\Activate.ps1
```

> Nota: en este entorno el venv tiene la carpeta `bin/` (en muchos Windows suele ser `Scripts/`). Usa la ruta que exista en tu proyecto.

### 2.3 Instalar dependencias (si hace falta)

Las dependencias principales ya están instaladas, pero puedes asegurarlas con:

```powershell
.\venv\bin\python.exe -m pip install django djangorestframework
```

### 2.4 Aplicar migraciones (base de datos)

```powershell
.\venv\bin\python.exe manage.py migrate
```

Esto crea/actualiza las tablas en `db.sqlite3`.

### 2.5 (Opcional) Crear superusuario para el admin

```powershell
.\venv\bin\python.exe manage.py createsuperuser
```

### 2.6 Levantar el servidor

```powershell
.\venv\bin\python.exe manage.py runserver
```

Servidor local:

- `http://127.0.0.1:8000/`

---

## 3) Verificar que la API funciona

Con el servidor corriendo, abre:

- `http://127.0.0.1:8000/api/saludo/` (endpoint de prueba)
- `http://127.0.0.1:8000/api/libros/` (CRUD de libros)
- `http://127.0.0.1:8000/admin/` (panel admin, si creaste superusuario)

Prueba rápida por consola (otra terminal):

```powershell
Invoke-RestMethod http://127.0.0.1:8000/api/saludo/
```

Respuesta esperada (ejemplo):

```json
{
  "mensaje": "Hola, esta es tu primera API con Django REST Framework",
  "ok": true
}
```

---

## 4) Comandos útiles del día a día

```powershell
# Revisar problemas de configuración
.\venv\bin\python.exe manage.py check

# Crear migraciones cuando cambias models.py
.\venv\bin\python.exe manage.py makemigrations

# Aplicar migraciones
.\venv\bin\python.exe manage.py migrate

# Ejecutar pruebas
.\venv\bin\python.exe manage.py test

# Levantar en otro puerto (si 8000 está ocupado)
.\venv\bin\python.exe manage.py runserver 8001
```

---

## 5) Cómo se inicializó este proyecto (desde cero)

Estos son los pasos usados para crear la base (referencia):

```powershell
# 1. Crear entorno virtual
python -m venv venv

# 2. Instalar dependencias
.\venv\bin\python.exe -m pip install django djangorestframework

# 3. Crear proyecto Django en la carpeta actual
.\venv\bin\python.exe -m django startproject config .

# 4. Crear app
.\venv\bin\python.exe manage.py startapp biblioteca

# 5. Registrar app y DRF en config/settings.py
#    - 'rest_framework'
#    - 'biblioteca'

# 6. Crear migraciones y aplicarlas
.\venv\bin\python.exe manage.py makemigrations
.\venv\bin\python.exe manage.py migrate

# 7. Ejecutar servidor
.\venv\bin\python.exe manage.py runserver
```

Además se configuraron:
- `config/urls.py` para incluir `api/`
- `biblioteca/models.py` (modelo `Libro`)
- `biblioteca/serializers.py` (serializer)
- `biblioteca/views.py` (endpoint `saludo` y `LibroViewSet`)
- `biblioteca/urls.py` (rutas de la app)

---

## 6) Problemas comunes

### "No module named rest_framework"
Estás usando un Python distinto al del entorno virtual. Ejecuta con:

```powershell
.\venv\bin\python.exe manage.py runserver
```

### Error al activar `Activate.ps1`
Ejecuta PowerShell y permite scripts para tu usuario:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

### Puerto 8000 ocupado
Usa otro puerto:

```powershell
.\venv\bin\python.exe manage.py runserver 8001
```

### Cambié modelos y da error de BD
Genera y aplica migraciones:

```powershell
.\venv\bin\python.exe manage.py makemigrations
.\venv\bin\python.exe manage.py migrate
```

---

## 7) Resumen rápido (lo mínimo para arrancar)

```powershell
cd "C:\Users\Julio Cesar Urquiza\Desktop\practica django rest"
.\venv\bin\python.exe manage.py migrate
.\venv\bin\python.exe manage.py runserver
```

Luego abre: `http://127.0.0.1:8000/api/saludo/`

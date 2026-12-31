# Módulo 11: Proyecto final

## Objetivo

Aplicar los conocimientos del curso creando una aplicación de consola en Visual Basic.

## Proyecto propuesto: Gestor de tareas

Vas a construir una aplicación que permita administrar una lista de tareas desde la consola.

### Funcionalidades mínimas

1. Mostrar un menú de opciones.
2. Agregar una tarea.
3. Listar tareas.
4. Marcar una tarea como completada.
5. Eliminar una tarea.
6. Guardar tareas en un archivo.
7. Cargar tareas desde un archivo al iniciar.
8. Salir del programa.

## Estructura sugerida

### Clase `Tarea`

```vb
Public Class Tarea
    Public Property Descripcion As String
    Public Property Completada As Boolean

    Public Sub New(descripcion As String, Optional completada As Boolean = False)
        Me.Descripcion = descripcion
        Me.Completada = completada
    End Sub

    Public Overrides Function ToString() As String
        Dim estado As String = If(Completada, "[X]", "[ ]")
        Return estado & " " & Descripcion
    End Function
End Class
```

### Menú

```text
=== GESTOR DE TAREAS ===
1. Agregar tarea
2. Listar tareas
3. Marcar tarea como completada
4. Eliminar tarea
5. Guardar tareas
6. Cargar tareas
0. Salir
```

## Guía de implementación

### Paso 1: Crear el proyecto

```bash
dotnet new console -lang VB -n GestorTareas
cd GestorTareas
```

### Paso 2: Modelar los datos

- Crea la clase `Tarea`.
- Usa una `List(Of Tarea)` para almacenar las tareas en memoria.

### Paso 3: Crear el menú

- Usa un bucle `Do...Loop`.
- Usa `Select Case` para ejecutar la opción elegida.

### Paso 4: Implementar operaciones

#### Agregar tarea
- Pide la descripción.
- Crea un objeto `Tarea` y agrégalo a la lista.

#### Listar tareas
- Recorre la lista con `For`.
- Muestra el índice y el estado de cada tarea.

#### Marcar como completada
- Pide el número de tarea.
- Valida que exista.
- Cambia `Completada` a `True`.

#### Eliminar tarea
- Pide el número de tarea.
- Valida que exista.
- Elimina el elemento de la lista.

### Paso 5: Persistencia en archivo

Puedes guardar cada tarea en un archivo de texto con un formato simple, por ejemplo:

```text
0|Estudiar Visual Basic
1|Hacer ejercicios
```

Donde:
- `0` = no completada
- `1` = completada

#### Ejemplo para guardar

```vb
Imports System.IO
Imports System.Collections.Generic

Sub GuardarTareas(tareas As List(Of Tarea), ruta As String)
    Dim lineas As New List(Of String)()

    For Each t As Tarea In tareas
        Dim estado As String = If(t.Completada, "1", "0")
        lineas.Add(estado & "|" & t.Descripcion)
    Next

    File.WriteAllLines(ruta, lineas)
End Sub
```

#### Ejemplo para cargar

```vb
Imports System.IO
Imports System.Collections.Generic

Sub CargarTareas(tareas As List(Of Tarea), ruta As String)
    tareas.Clear()

    If Not File.Exists(ruta) Then
        Return
    End If

    Dim lineas() As String = File.ReadAllLines(ruta)
    For Each linea As String In lineas
        Dim partes() As String = linea.Split("|"c)
        If partes.Length = 2 Then
            Dim completada As Boolean = (partes(0) = "1")
            tareas.Add(New Tarea(partes(1), completada))
        End If
    Next
End Sub
```

### Paso 6: Manejo de errores

- Usa `Integer.TryParse` para validar opciones y números.
- Usa `Try...Catch` al leer o escribir archivos.
- Verifica índices antes de acceder a la lista.

## Criterios de evaluación

- El programa compila y se ejecuta sin errores.
- El menú funciona correctamente.
- Las operaciones validan entradas del usuario.
- Las tareas se guardan y cargan correctamente.
- El código está organizado en procedimientos/funciones.

## Mejoras opcionales

- Permitir editar la descripción de una tarea.
- Filtrar tareas pendientes o completadas.
- Agregar fecha de creación.
- Guardar en formato JSON.
- Agregar colores en consola para mejorar la interfaz.

## Reto extra

Convierte el gestor de tareas en un gestor de inventario o de contactos reutilizando la misma estructura:

- Modelo (clase)
- Lista en memoria
- Menú
- Operaciones CRUD
- Persistencia en archivo

---

## Cierre del curso

Si completaste este proyecto, ya dominas las bases de Visual Basic .NET:

- Sintaxis y tipos de datos
- Control de flujo
- Procedimientos y funciones
- Colecciones
- Manejo de errores
- Archivos
- POO básica

El siguiente paso recomendado es aprender **Windows Forms** o **WPF** para crear aplicaciones gráficas con Visual Basic.

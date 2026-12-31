# Módulo 9: Trabajo con archivos

Visual Basic puede leer y escribir archivos usando clases del espacio de nombres `System.IO`.

## Importar `System.IO`

```vb
Imports System.IO
```

## Escribir un archivo de texto

### Crear o sobrescribir un archivo

```vb
Imports System.IO

Module Program
    Sub Main()
        Dim ruta As String = "notas.txt"
        Dim contenido As String = "Hola, este es un archivo de prueba."

        File.WriteAllText(ruta, contenido)
        Console.WriteLine("Archivo creado correctamente.")
    End Sub
End Module
```

### Escribir varias líneas

```vb
Imports System.IO

Module Program
    Sub Main()
        Dim ruta As String = "tareas.txt"
        Dim lineas() As String = {
            "1. Estudiar Visual Basic",
            "2. Hacer ejercicios",
            "3. Crear un proyecto"
        }

        File.WriteAllLines(ruta, lineas)
        Console.WriteLine("Archivo guardado.")
    End Sub
End Module
```

## Leer un archivo de texto

### Leer todo el contenido

```vb
Imports System.IO

Module Program
    Sub Main()
        Dim ruta As String = "notas.txt"

        If File.Exists(ruta) Then
            Dim contenido As String = File.ReadAllText(ruta)
            Console.WriteLine(contenido)
        Else
            Console.WriteLine("El archivo no existe.")
        End If
    End Sub
End Module
```

### Leer línea por línea

```vb
Imports System.IO

Module Program
    Sub Main()
        Dim ruta As String = "tareas.txt"

        If File.Exists(ruta) Then
            Dim lineas() As String = File.ReadAllLines(ruta)

            For Each linea As String In lineas
                Console.WriteLine(linea)
            Next
        Else
            Console.WriteLine("No se encontró el archivo.")
        End If
    End Sub
End Module
```

## Agregar contenido (append)

```vb
Imports System.IO

Module Program
    Sub Main()
        Dim ruta As String = "registro.txt"
        Dim linea As String = "Entrada: " & DateTime.Now.ToString()

        File.AppendAllText(ruta, linea & Environment.NewLine)
        Console.WriteLine("Línea agregada.")
    End Sub
End Module
```

## Usar `StreamWriter` y `StreamReader`

Estas clases son útiles cuando necesitas más control.

### Escribir con `StreamWriter`

```vb
Imports System.IO

Module Program
    Sub Main()
        Using escritor As New StreamWriter("datos.txt")
            escritor.WriteLine("Nombre: Ana")
            escritor.WriteLine("Edad: 30")
        End Using

        Console.WriteLine("Datos guardados.")
    End Sub
End Module
```

### Leer con `StreamReader`

```vb
Imports System.IO

Module Program
    Sub Main()
        Using lector As New StreamReader("datos.txt")
            Dim linea As String
            linea = lector.ReadLine()

            While linea IsNot Nothing
                Console.WriteLine(linea)
                linea = lector.ReadLine()
            End While
        End Using
    End Sub
End Module
```

> La instrucción `Using` asegura que el archivo se cierre correctamente al terminar.

## Comprobar existencia y eliminar archivos

```vb
Imports System.IO

Dim ruta As String = "temporal.txt"

If File.Exists(ruta) Then
    File.Delete(ruta)
    Console.WriteLine("Archivo eliminado.")
End If
```

## Trabajar con rutas

```vb
Imports System.IO

Dim carpeta As String = "C:\MiCarpeta"
Dim archivo As String = "notas.txt"
Dim rutaCompleta As String = Path.Combine(carpeta, archivo)

Console.WriteLine(rutaCompleta)
```

## Manejo de errores al trabajar con archivos

```vb
Imports System.IO

Module Program
    Sub Main()
        Dim ruta As String = "datos.txt"

        Try
            Dim contenido As String = File.ReadAllText(ruta)
            Console.WriteLine(contenido)
        Catch ex As FileNotFoundException
            Console.WriteLine("El archivo no fue encontrado.")
        Catch ex As UnauthorizedAccessException
            Console.WriteLine("No tienes permisos para acceder al archivo.")
        Catch ex As IOException
            Console.WriteLine("Error de entrada/salida: " & ex.Message)
        End Try
    End Sub
End Module
```

## Ejercicios

1. Crea un programa que guarde una lista de compras en un archivo.
2. Lee el archivo y muestra su contenido numerado.
3. Crea un registro de visitas que agregue una línea con fecha y hora cada vez que se ejecute.
4. Pide al usuario un nombre de archivo y muestra un mensaje si no existe.

---

Siguiente: [Módulo 10: Programación orientada a objetos (básica)](10-poo-basica.md)

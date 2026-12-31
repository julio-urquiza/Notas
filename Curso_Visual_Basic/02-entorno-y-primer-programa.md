# Módulo 2: Entorno de trabajo y primer programa

## Herramientas recomendadas

### Opción 1: Visual Studio (recomendada)
- Descarga **Visual Studio Community** (gratuito).
- Durante la instalación, selecciona la carga de trabajo **".NET desktop development"**.
- Incluye editor, compilador, depurador y plantillas de proyecto.

### Opción 2: .NET SDK + editor de código
- Instala el **.NET SDK** desde el sitio oficial de .NET.
- Usa un editor como **Visual Studio Code**.
- Compila y ejecuta desde la terminal.

## Crear un proyecto de consola con .NET CLI

Abre una terminal y ejecuta:

```bash
dotnet new console -lang VB -n HolaVB
cd HolaVB
dotnet run
```

Esto crea y ejecuta una aplicación de consola en Visual Basic.

## Estructura básica de un programa

```vb
Imports System

Module Program
    Sub Main(args As String())
        Console.WriteLine("Hola, mundo!")
    End Sub
End Module
```

### Explicación

- `Imports System`: Permite usar clases del espacio de nombres `System` (como `Console`).
- `Module Program`: Define un módulo llamado `Program`.
- `Sub Main(...)`: Punto de entrada del programa.
- `Console.WriteLine(...)`: Muestra texto en la consola y agrega un salto de línea.
- `End Sub` / `End Module`: Cierran el bloque.

## Entrada y salida básica

```vb
Module Program
    Sub Main()
        Console.Write("Escribe tu nombre: ")
        Dim nombre As String = Console.ReadLine()

        Console.WriteLine("Hola, " & nombre & "!")
        Console.WriteLine("Presiona una tecla para salir...")
        Console.ReadKey()
    End Sub
End Module
```

### Qué hace este programa

1. Pide el nombre al usuario.
2. Lee el texto ingresado con `Console.ReadLine()`.
3. Muestra un saludo personalizado.
4. Espera una tecla antes de cerrar.

## Compilar y ejecutar

### Con Visual Studio
- Presiona **F5** para ejecutar con depuración.
- Presiona **Ctrl + F5** para ejecutar sin depuración.

### Con .NET CLI
```bash
dotnet build   # Compila
dotnet run     # Compila y ejecuta
```

## Errores comunes

- **Olvidar cerrar bloques:** Todo `Sub` debe terminar con `End Sub`.
- **Mayúsculas/minúsculas en cadenas:** El texto dentro de comillas se muestra tal cual.
- **Usar comillas incorrectas:** En VB se usan comillas dobles `"`.
- **No guardar el archivo:** Asegúrate de guardar antes de compilar.

## Ejercicios

1. Crea un programa que muestre tu nombre y tu ciudad.
2. Modifica el programa para pedir nombre y edad, y luego mostrar ambos datos.
3. Escribe un programa que muestre este mensaje en dos líneas:
   - `Bienvenido al curso`
   - `de Visual Basic`

---

Siguiente: [Módulo 3: Variables y tipos de datos](03-variables-y-tipos-de-datos.md)

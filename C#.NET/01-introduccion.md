# Módulo 1: Introducción a C# y .NET

## ¿Qué es C#?

C# es un lenguaje de programación orientado a objetos, fuenteamente tipado, desarrollado por Microsoft. Combina la potencia de C++ con la simplicidad de Visual Basic.

### Características principales:
- **Fuertemente tipado** - Errores en tiempo de compilación
- **Orientado a objetos** - Clases, herencia, polimorfismo
- **Gestión automática de memoria** - Garbage Collector
- **Sintaxis similar a C/C++/Java** - Fácil transición para programadores de estos lenguajes

## ¿Qué es .NET?

.NET es el framework/plataforma de ejecución que incluye:

| Componente | Descripción |
|------------|-------------|
| **CLR** (Common Language Runtime) | Entorno de ejecución que gestiona memoria, seguridad y excepciones |
| **BCL** (Base Class Library) | Biblioteca estándar con miles de clases |
| **C#** | El lenguaje de programación |
| **F# / VB.NET** | Otros lenguajes compatibles con .NET |

### Versiones recientes:
- **.NET 8** (LTS) - Versión actual estable
- **.NET 9** - Última versión (preview/estable según fecha)

## Crear tu primer proyecto

```bash
# Crear consola vacía
dotnet new console -n MiPrimerProyecto

# Entrar al directorio
cd MiPrimerProyecto

# Ejecutar
dotnet run
```

### Estructura de un proyecto:

```
MiPrimerProyecto/
├── MiPrimerProyecto.csproj    # Archivo de proyecto (configuración)
├── Program.cs                 # Punto de entrada
└── bin/                       # Compilación
    └── Debug/
        └── net8.0/
```

## El archivo .csproj

```xml
<Project Sdk="Microsoft.NET.Sdk">
  <PropertyGroup>
    <OutputType>Exe</OutputType>
    <TargetFramework>net8.0</TargetFramework>
    <ImplicitUsings>enable</ImplicitUsings>
    <Nullable>enable</Nullable>
  </PropertyGroup>
</Project>
```

- `TargetFramework` - Versión de .NET objetivo
- `ImplicitUsings` - Importa namespaces comunes automáticamente
- `Nullable` - Habilita advertencias para nullables

## Hello World Moderno

```csharp
// Program.cs (con top-level statements)
Console.WriteLine("¡Hola, Mundo!");
```

En versiones anteriores o si prefieres la sintaxis clásica:

```csharp
namespace MiPrimerProyecto
{
    class Program
    {
        static void Main(string[] args)
        {
            Console.WriteLine("¡Hola, Mundo!");
        }
    }
}
```

## Ejercicio 1.1

1. Crea una nueva consola: `dotnet new console -n Ejercicio1`
2. Modifica `Program.cs` para que imprima tu nombre y la fecha actual
3. Ejecuta con `dotnet run`

### Solución esperada:

```csharp
Console.WriteLine($"Hola, soy [Tu Nombre]");
Console.WriteLine($"Fecha: {DateTime.Now:dd/MM/yyyy HH:mm}");
```

## Ejercicio 1.2

Explora los comandos CLI de .NET:

```bash
# Ver todos los templates disponibles
dotnet new list

# Crear proyecto de biblioteca de clases
dotnet new classlib -n MiBiblioteca

# Crear proyecto de prueba
dotnet new xunit -n MisPruebas
```

---

**Siguiente:** [Módulo 2: Sintaxis y Tipos de Datos](02-sintaxis-tipos.md)

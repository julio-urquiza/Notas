# Módulo 3: Estructuras de Control

## Condicionales

### if / else if / else

```csharp
int edad = 20;

if (edad < 13)
{
    Console.WriteLine("Niño");
}
else if (edad < 18)
{
    Console.WriteLine("Adolescente");
}
else if (edad < 65)
{
    Console.WriteLine("Adulto");
}
else
{
    Console.WriteLine("Mayor");
}
```

### switch

```csharp
string dia = "Lunes";

switch (dia)
{
    case "Lunes":
    case "Martes":
    case "Miercoles":
    case "Jueves":
    case "Viernes":
        Console.WriteLine("Día laboral");
        break;
    case "Sabado":
    case "Domingo":
        Console.WriteLine("Fin de semana");
        break;
    default:
        Console.WriteLine("Día inválido");
        break;
}

// Switch expression (C# 8+)
string tipo = dia switch
{
    "Lunes" or "Martes" or "Miercoles" or "Jueves" or "Viernes" 
        => "Laboral",
    "Sabado" or "Domingo" 
        => "Fin de semana",
    _ => "Inválido"
};
```

### Pattern Matching

```csharp
object objeto = 42;

// Type pattern
if (objeto is int numero)
{
    Console.WriteLine($"Es un entero: {numero}");
}

// Property pattern
if (objeto is int n and > 0 and < 100)
{
    Console.WriteLine($"Entero positivo menor a 100: {n}");
}

// Switch con patterns
string Classificar(object obj) => obj switch
{
    int n when n > 0 => "Entero positivo",
    int n when n < 0 => "Entero negativo",
    int => "Cero",
    string s => $"String de longitud {s.Length}",
    null => "Nulo",
    _ => "Otro tipo"
};
```

## Bucles

### for

```csharp
for (int i = 0; i < 10; i++)
{
    Console.Write($"{i} ");
}
// Salida: 0 1 2 3 4 5 6 7 8 9

// Iterar array
string[] frutas = { "Manzana", "Banana", "Naranja" };
for (int i = 0; i < frutas.Length; i++)
{
    Console.WriteLine($"{i}: {frutas[i]}");
}
```

### foreach

```csharp
string[] frutas = { "Manzana", "Banana", "Naranja" };

foreach (string fruta in frutas)
{
    Console.WriteLine(fruta);
}

// Con índice (usando LINQ)
foreach (var (fruta, indice) in frutas.Select((f, i) => (f, i)))
{
    Console.WriteLine($"{indice}: {fruta}");
}
```

### while

```csharp
int contador = 0;
while (contador < 5)
{
    Console.Write($"{contador} ");
    contador++;
}
// Salida: 0 1 2 3 4
```

### do-while

```csharp
int intentos = 0;
do
{
    intentos++;
    Console.WriteLine($"Intento {intentos}");
} while (intentos < 3);
// Se ejecuta al menos una vez
```

## break, continue, return

```csharp
// break - Sale del bucle
for (int i = 0; i < 100; i++)
{
    if (i == 5) break;  // Se detiene en 5
    Console.Write($"{i} ");
}
// Salida: 0 1 2 3 4

// continue - Salta a la siguiente iteración
for (int i = 0; i < 10; i++)
{
    if (i % 2 == 0) continue;  // Salta pares
    Console.Write($"{i} ");
}
// Salida: 1 3 5 7 9
```

## Iteradores personalizados con yield

```csharp
// yield return - Genera valores de forma perezosa (lazy)
IEnumerable<int> NumerosPares(int hasta)
{
    for (int i = 0; i <= hasta; i++)
    {
        if (i % 2 == 0)
        {
            yield return i;
        }
    }
}

// Uso
foreach (int par in NumerosPares(10))
{
    Console.Write($"{par} ");
}
// Salida: 0 2 4 6 8 10

// yield break - Termina la iteración
IEnumerable<int> NumerosHasta(int limite, int maximo)
{
    for (int i = 1; i <= limite; i++)
    {
        if (i > maximo) yield break;
        yield return i;
    }
}
```

## Expresiones con switch y pattern matching

```csharp
// Ejemplo práctico: calculadora de descuentos
decimal CalcularDescuento(string tipoCliente, decimal total)
{
    return (tipoCliente, total) switch
    {
        ("Premium", > 1000) => total * 0.20m,
        ("Premium", _) => total * 0.15m,
        ("Regular", > 500) => total * 0.10m,
        ("Regular", _) => total * 0.05m,
        ("Nuevo", _) => total * 0.03m,
        _ => 0
    };
}

// Uso
Console.WriteLine(CalcularDescuento("Premium", 1500));  // 300
Console.WriteLine(CalcularDescuento("Regular", 300));   // 15
```

## Ejercicio 3.1

Crea un programa que:
1. Pida un número al usuario con `Console.ReadLine()`
2. Determine si es par o impar
3. Determine si es positivo, negativo o cero
4. Use pattern matching

```csharp
Console.Write("Ingresa un número: ");
string? input = Console.ReadLine();
// Tu código aquí...
```

## Ejercicio 3.2

Implementa una función que use `yield return` para generar la secuencia de Fibonacci hasta un límite dado.

```csharp
IEnumerable<int> Fibonacci(int hasta)
{
    // Tu código aquí
}
```

---

**Siguiente:** [Módulo 4: Programación Orientada a Objetos](04-poo.md)

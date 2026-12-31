# Módulo 3: Variables y tipos de datos

## ¿Qué es una variable?

Una **variable** es un espacio en memoria que almacena un valor. En Visual Basic, las variables se declaran normalmente con `Dim`.

```vb
Dim edad As Integer
edad = 25
```

También puedes declarar y asignar en una sola línea:

```vb
Dim nombre As String = "Ana"
```

## Reglas para nombrar variables

- Deben comenzar con una letra o guion bajo.
- No pueden contener espacios.
- No deben usar palabras reservadas del lenguaje.
- Usa nombres descriptivos: `precioTotal`, `cantidadAlumnos`.

Ejemplos válidos:
- `nombre`
- `edad`
- `totalCompra`

Ejemplos no recomendados:
- `x` (poco descriptivo, salvo casos simples)
- `dato1`, `dato2` (ambiguos)

## Tipos de datos comunes

| Tipo | Descripción | Ejemplo |
|---|---|---|
| `Integer` | Números enteros | `10`, `-3` |
| `Long` | Enteros grandes | `1000000000` |
| `Double` | Números con decimales | `3.14`, `-0.5` |
| `Decimal` | Decimales de alta precisión (ideal para dinero) | `19.99D` |
| `String` | Texto | `"Hola"` |
| `Char` | Un solo carácter | `"A"c` |
| `Boolean` | Verdadero o falso | `True`, `False` |
| `Date` | Fecha y hora | `#2026-12-31#` |

## Ejemplos

```vb
Module Program
    Sub Main()
        Dim nombre As String = "Lucía"
        Dim edad As Integer = 30
        Dim altura As Double = 1.68
        Dim esEstudiante As Boolean = False
        Dim inicial As Char = "L"c
        Dim fechaRegistro As Date = #2026-12-31#

        Console.WriteLine("Nombre: " & nombre)
        Console.WriteLine("Edad: " & edad)
        Console.WriteLine("Altura: " & altura)
        Console.WriteLine("¿Es estudiante?: " & esEstudiante)
        Console.WriteLine("Inicial: " & inicial)
        Console.WriteLine("Fecha: " & fechaRegistro)
    End Sub
End Module
```

## Conversión de tipos

A veces necesitas convertir datos, por ejemplo, texto ingresado por consola a número.

```vb
Module Program
    Sub Main()
        Console.Write("Ingresa tu edad: ")
        Dim texto As String = Console.ReadLine()

        Dim edad As Integer = Convert.ToInt32(texto)
        Console.WriteLine("El próximo año tendrás " & (edad + 1) & " años.")
    End Sub
End Module
```

### Funciones de conversión útiles

- `CInt()` / `Convert.ToInt32()` -> entero
- `CDbl()` / `Convert.ToDouble()` -> doble
- `CDec()` / `Convert.ToDecimal()` -> decimal
- `CStr()` / `Convert.ToString()` -> texto
- `CBool()` / `Convert.ToBoolean()` -> booleano

## Inferencia de tipos

VB puede inferir el tipo si se habilita `Option Infer`:

```vb
Dim mensaje = "Hola"   ' Se infiere como String
Dim cantidad = 10      ' Se infiere como Integer
```

Aun así, declarar el tipo explícitamente suele mejorar la claridad.

## Constantes

Una constante no cambia su valor durante la ejecución.

```vb
Const PI As Double = 3.14159
Const IVA As Decimal = 0.16D
```

## Ejercicios

1. Declara variables para almacenar: nombre de producto, precio, cantidad y disponibilidad.
2. Pide al usuario dos números y muestra su suma.
3. Crea una constante `DESCUENTO` y calcula el precio final de un producto.
4. ¿Qué tipo de dato usarías para representar dinero? ¿Por qué?

---

Siguiente: [Módulo 4: Operadores y expresiones](04-operadores-y-expresiones.md)

# Módulo 4: Operadores y expresiones

## ¿Qué es una expresión?

Una **expresión** es una combinación de valores, variables y operadores que produce un resultado.

```vb
Dim total As Integer = 5 + 3 * 2  ' total = 11
```

## Operadores aritméticos

| Operador | Operación | Ejemplo | Resultado |
|---|---|---:|---:|
| `+` | Suma | `5 + 2` | `7` |
| `-` | Resta | `5 - 2` | `3` |
| `*` | Multiplicación | `5 * 2` | `10` |
| `/` | División | `5 / 2` | `2.5` |
| `\` | División entera | `5 \ 2` | `2` |
| `Mod` | Módulo (residuo) | `5 Mod 2` | `1` |
| `^` | Potencia | `2 ^ 3` | `8` |

### Ejemplo

```vb
Module Program
    Sub Main()
        Dim a As Integer = 10
        Dim b As Integer = 3

        Console.WriteLine("Suma: " & (a + b))
        Console.WriteLine("Resta: " & (a - b))
        Console.WriteLine("Multiplicación: " & (a * b))
        Console.WriteLine("División: " & (a / b))
        Console.WriteLine("División entera: " & (a \ b))
        Console.WriteLine("Módulo: " & (a Mod b))
        Console.WriteLine("Potencia: " & (a ^ b))
    End Sub
End Module
```

## Operadores de asignación

```vb
Dim x As Integer = 10
x += 5   ' x = 15
x -= 3   ' x = 12
x *= 2   ' x = 24
x /= 4   ' x = 6
```

## Operadores de comparación

Devuelven un valor `Boolean` (`True` o `False`).

| Operador | Significado | Ejemplo |
|---|---|---|
| `=` | Igual a | `a = b` |
| `<>` | Distinto de | `a <> b` |
| `>` | Mayor que | `a > b` |
| `<` | Menor que | `a < b` |
| `>=` | Mayor o igual que | `a >= b` |
| `<=` | Menor o igual que | `a <= b` |

## Operadores lógicos

| Operador | Descripción | Ejemplo |
|---|---|---|
| `And` | Verdadero si ambas condiciones son verdaderas | `(a > 0) And (b > 0)` |
| `Or` | Verdadero si al menos una es verdadera | `(a > 0) Or (b > 0)` |
| `Not` | Invierte el valor lógico | `Not (a > 0)` |
| `AndAlso` | And con evaluación en cortocircuito | `(a <> 0) AndAlso (10 / a > 1)` |
| `OrElse` | Or con evaluación en cortocircuito | `(a = 0) OrElse (10 / a > 1)` |

> Recomendación: usa `AndAlso` y `OrElse` cuando quieras evitar evaluar la segunda condición innecesariamente.

## Concatenación de cadenas

```vb
Dim nombre As String = "Ana"
Dim saludo As String = "Hola, " & nombre
Console.WriteLine(saludo)
```

También puedes usar interpolación de cadenas:

```vb
Dim nombre As String = "Ana"
Dim edad As Integer = 25
Console.WriteLine($"Hola, {nombre}. Tienes {edad} años.")
```

## Precedencia de operadores

Visual Basic evalúa las expresiones en un orden determinado:

1. Paréntesis `()`
2. Potencia `^`
3. Multiplicación y división `*`, `/`
4. División entera `\`
5. Módulo `Mod`
6. Suma y resta `+`, `-`
7. Comparaciones
8. Operadores lógicos

Ejemplo:

```vb
Dim resultado As Integer = (5 + 3) * 2  ' 16
```

## Ejercicios

1. Pide dos números y muestra suma, resta, multiplicación y división.
2. Pide un número y determina si es par o impar usando `Mod`.
3. Pide la edad de una persona y muestra si es mayor o igual a 18.
4. Calcula el área de un círculo pidiendo el radio (`area = PI * radio ^ 2`).

---

Siguiente: [Módulo 5: Estructuras de control](05-estructuras-de-control.md)

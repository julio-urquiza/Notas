# Módulo 6: Procedimientos y funciones

Dividir un programa en partes pequeñas facilita su lectura, reutilización y mantenimiento.

## `Sub` (procedimientos)

Un `Sub` ejecuta una serie de instrucciones pero **no devuelve** un valor.

```vb
Module Program
    Sub Main()
        Saludar()
    End Sub

    Sub Saludar()
        Console.WriteLine("Hola desde un procedimiento.")
    End Sub
End Module
```

### Procedimiento con parámetros

```vb
Sub Saludar(nombre As String)
    Console.WriteLine("Hola, " & nombre)
End Sub
```

Uso:

```vb
Saludar("María")
```

## `Function` (funciones)

Una `Function` ejecuta instrucciones y **devuelve** un valor.

```vb
Function Sumar(a As Integer, b As Integer) As Integer
    Return a + b
End Function
```

Uso:

```vb
Dim resultado As Integer = Sumar(3, 4)
Console.WriteLine(resultado) ' 7
```

## Ejemplo completo

```vb
Module Program
    Sub Main()
        MostrarEncabezado("Calculadora")

        Dim x As Double = 10
        Dim y As Double = 4

        Console.WriteLine("Suma: " & Sumar(x, y))
        Console.WriteLine("Resta: " & Restar(x, y))
        Console.WriteLine("Multiplicación: " & Multiplicar(x, y))
        Console.WriteLine("División: " & Dividir(x, y))
    End Sub

    Sub MostrarEncabezado(titulo As String)
        Console.WriteLine("====================")
        Console.WriteLine(titulo)
        Console.WriteLine("====================")
    End Sub

    Function Sumar(a As Double, b As Double) As Double
        Return a + b
    End Function

    Function Restar(a As Double, b As Double) As Double
        Return a - b
    End Function

    Function Multiplicar(a As Double, b As Double) As Double
        Return a * b
    End Function

    Function Dividir(a As Double, b As Double) As Double
        If b = 0 Then
            Console.WriteLine("No se puede dividir entre cero.")
            Return 0
        End If
        Return a / b
    End Function
End Module
```

## Parámetros por valor y por referencia

### `ByVal` (por valor)
Pasa una copia del valor. Los cambios dentro del procedimiento no afectan la variable original.

```vb
Sub Incrementar(ByVal numero As Integer)
    numero += 1
End Sub
```

### `ByRef` (por referencia)
Pasa una referencia a la variable original. Los cambios sí afectan la variable original.

```vb
Sub Incrementar(ByRef numero As Integer)
    numero += 1
End Sub
```

Ejemplo:

```vb
Module Program
    Sub Main()
        Dim valor As Integer = 10
        Incrementar(valor)
        Console.WriteLine(valor) ' 11 si es ByRef
    End Sub

    Sub Incrementar(ByRef numero As Integer)
        numero += 1
    End Sub
End Module
```

## Parámetros opcionales

```vb
Sub Saludar(nombre As String, Optional saludo As String = "Hola")
    Console.WriteLine(saludo & ", " & nombre)
End Sub
```

Uso:

```vb
Saludar("Ana")               ' Hola, Ana
Saludar("Ana", "Bienvenida")  ' Bienvenida, Ana
```

## Sobrecarga (concepto básico)

Puedes definir funciones con el mismo nombre pero diferentes parámetros.

```vb
Function Area(lado As Double) As Double
    Return lado * lado
End Function

Function Area(base As Double, altura As Double) As Double
    Return base * altura
End Function
```

## Buenas prácticas

- Usa nombres que describan la acción: `CalcularTotal`, `MostrarMenu`.
- Mantén los procedimientos cortos y con una responsabilidad clara.
- Valida parámetros cuando sea necesario.
- Evita usar `ByRef` si no necesitas modificar la variable original.

## Ejercicios

1. Crea una función que reciba un número y devuelva `True` si es par.
2. Crea un procedimiento que reciba un nombre y una edad y muestre un mensaje.
3. Crea una función `CalcularIVA(monto As Decimal)` que devuelva el IVA (16%).
4. Crea una función que reciba tres números y devuelva el mayor.

---

Siguiente: [Módulo 7: Arreglos y colecciones](07-arreglos-y-colecciones.md)

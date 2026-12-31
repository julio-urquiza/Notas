# Módulo 5: Estructuras de control

Las estructuras de control permiten decidir qué instrucciones ejecutar y cuántas veces repetirlas.

## Condicionales

### `If...Then`

```vb
Dim edad As Integer = 20

If edad >= 18 Then
    Console.WriteLine("Eres mayor de edad.")
End If
```

### `If...Then...Else`

```vb
Dim edad As Integer = 16

If edad >= 18 Then
    Console.WriteLine("Eres mayor de edad.")
Else
    Console.WriteLine("Eres menor de edad.")
End If
```

### `If...ElseIf...Else`

```vb
Dim nota As Integer = 85

If nota >= 90 Then
    Console.WriteLine("Excelente")
ElseIf nota >= 70 Then
    Console.WriteLine("Aprobado")
Else
    Console.WriteLine("Reprobado")
End If
```

### `Select Case`

Útil cuando se compara una misma variable con varios valores.

```vb
Dim opcion As Integer = 2

Select Case opcion
    Case 1
        Console.WriteLine("Nuevo archivo")
    Case 2
        Console.WriteLine("Abrir archivo")
    Case 3
        Console.WriteLine("Salir")
    Case Else
        Console.WriteLine("Opción no válida")
End Select
```

También permite rangos:

```vb
Dim calificacion As Integer = 82

Select Case calificacion
    Case 90 To 100
        Console.WriteLine("A")
    Case 80 To 89
        Console.WriteLine("B")
    Case 70 To 79
        Console.WriteLine("C")
    Case Else
        Console.WriteLine("Necesita mejorar")
End Select
```

## Bucles

### `For...Next`

Se usa cuando conoces cuántas repeticiones necesitas.

```vb
For i As Integer = 1 To 5
    Console.WriteLine("Iteración: " & i)
Next
```

Con paso personalizado:

```vb
For i As Integer = 0 To 10 Step 2
    Console.WriteLine(i)
Next
```

Cuenta regresiva:

```vb
For i As Integer = 5 To 1 Step -1
    Console.WriteLine(i)
Next
```

### `While...End While`

Se repite mientras la condición sea verdadera.

```vb
Dim contador As Integer = 1

While contador <= 5
    Console.WriteLine("Contador: " & contador)
    contador += 1
End While
```

### `Do...Loop`

Existen varias formas:

```vb
' Se ejecuta mientras la condición sea verdadera
Dim n As Integer = 1
Do While n <= 3
    Console.WriteLine(n)
    n += 1
Loop
```

```vb
' Se ejecuta al menos una vez
Dim numero As Integer
Do
    Console.Write("Ingresa un número mayor a 0: ")
    numero = Convert.ToInt32(Console.ReadLine())
Loop While numero <= 0
```

## Control de bucles

- `Exit For` / `Exit While` / `Exit Do`: sale del bucle.
- `Continue For` / `Continue While` / `Continue Do`: salta a la siguiente iteración.

```vb
For i As Integer = 1 To 10
    If i = 5 Then
        Continue For ' Salta el 5
    End If
    If i = 8 Then
        Exit For ' Termina en 8
    End If
    Console.WriteLine(i)
Next
```

## Ejemplo completo: menú simple

```vb
Module Program
    Sub Main()
        Dim opcion As Integer

        Do
            Console.WriteLine("=== MENÚ ===")
            Console.WriteLine("1. Saludar")
            Console.WriteLine("2. Mostrar fecha")
            Console.WriteLine("0. Salir")
            Console.Write("Elige una opción: ")
            opcion = Convert.ToInt32(Console.ReadLine())

            Select Case opcion
                Case 1
                    Console.WriteLine("¡Hola!")
                Case 2
                    Console.WriteLine("Fecha: " & DateTime.Now)
                Case 0
                    Console.WriteLine("Saliendo...")
                Case Else
                    Console.WriteLine("Opción inválida.")
            End Select

            Console.WriteLine()
        Loop While opcion <> 0
    End Sub
End Module
```

## Ejercicios

1. Pide un número e indica si es positivo, negativo o cero.
2. Muestra los números del 1 al 10 con un `For`.
3. Pide un número y muestra su tabla de multiplicar del 1 al 10.
4. Crea un menú que permita sumar o restar dos números hasta que el usuario elija salir.

---

Siguiente: [Módulo 6: Procedimientos y funciones](06-procedimientos-y-funciones.md)

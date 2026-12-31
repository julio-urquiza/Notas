# Módulo 8: Manejo de errores

Los errores son inevitables. Aprender a manejarlos hace que tus programas sean más robustos y fáciles de usar.

## Tipos de errores

- **Errores de sintaxis:** El código no cumple las reglas del lenguaje (detectados al compilar).
- **Errores en tiempo de ejecución:** Ocurren mientras el programa se ejecuta (por ejemplo, dividir entre cero).
- **Errores lógicos:** El programa corre, pero produce resultados incorrectos.

## `Try...Catch...Finally`

La estructura principal para manejar excepciones en VB.NET es `Try...Catch`.

```vb
Module Program
    Sub Main()
        Try
            Console.Write("Ingresa un número: ")
            Dim numero As Integer = Convert.ToInt32(Console.ReadLine())
            Console.WriteLine("El doble es: " & (numero * 2))
        Catch ex As Exception
            Console.WriteLine("Ocurrió un error: " & ex.Message)
        End Try
    End Sub
End Module
```

### ¿Cómo funciona?

- `Try`: contiene el código que puede fallar.
- `Catch`: captura la excepción si ocurre un error.
- `Finally` (opcional): se ejecuta siempre, ocurra o no un error.

## Ejemplo con `Finally`

```vb
Try
    Console.WriteLine("Abriendo recurso...")
    ' Código que podría fallar
Catch ex As Exception
    Console.WriteLine("Error: " & ex.Message)
Finally
    Console.WriteLine("Cerrando recurso (esto se ejecuta siempre).")
End Try
```

## Capturar excepciones específicas

Es mejor capturar errores específicos cuando sea posible.

```vb
Module Program
    Sub Main()
        Try
            Console.Write("Ingresa el numerador: ")
            Dim a As Integer = Convert.ToInt32(Console.ReadLine())

            Console.Write("Ingresa el denominador: ")
            Dim b As Integer = Convert.ToInt32(Console.ReadLine())

            Dim resultado As Double = a / b
            Console.WriteLine("Resultado: " & resultado)

        Catch ex As FormatException
            Console.WriteLine("Debes ingresar un número válido.")
        Catch ex As DivideByZeroException
            Console.WriteLine("No se puede dividir entre cero.")
        Catch ex As OverflowException
            Console.WriteLine("El número es demasiado grande o pequeño.")
        Catch ex As Exception
            Console.WriteLine("Error inesperado: " & ex.Message)
        End Try
    End Sub
End Module
```

## Lanzar excepciones con `Throw`

Puedes generar una excepción cuando una condición no es válida.

```vb
Function CalcularRaiz(numero As Double) As Double
    If numero < 0 Then
        Throw New ArgumentException("El número no puede ser negativo.")
    End If
    Return Math.Sqrt(numero)
End Function
```

## Validación vs. excepciones

No uses excepciones para todo. A veces es mejor validar antes.

```vb
Console.Write("Ingresa tu edad: ")
Dim texto As String = Console.ReadLine()
Dim edad As Integer

If Integer.TryParse(texto, edad) Then
    Console.WriteLine("Edad válida: " & edad)
Else
    Console.WriteLine("Entrada inválida. Debes ingresar un número entero.")
End If
```

`TryParse` es útil porque evita la excepción cuando la conversión falla.

## Buenas prácticas

- No captures excepciones genéricas si puedes manejar casos específicos.
- Muestra mensajes claros al usuario.
- No ocultes errores importantes sin registrarlos.
- Usa validaciones para prevenir errores esperables.
- Usa `Finally` para liberar recursos.

## Ejercicios

1. Pide dos números y maneja el error si el usuario ingresa texto.
2. Crea un programa que lea una edad y valide que esté entre 0 y 120.
3. Implementa una función que reciba un divisor y lance una excepción si es cero.
4. Usa `Integer.TryParse` para solicitar un número hasta que la entrada sea válida.

---

Siguiente: [Módulo 9: Trabajo con archivos](09-archivos.md)

# Módulo 10: Programación orientada a objetos (básica)

La **Programación Orientada a Objetos (POO)** organiza el código en torno a objetos que combinan datos (propiedades) y comportamientos (métodos).

## Conceptos básicos

- **Clase:** Plantilla o molde para crear objetos.
- **Objeto:** Instancia de una clase.
- **Propiedad:** Dato asociado al objeto.
- **Método:** Acción que el objeto puede realizar.
- **Constructor:** Método especial que se ejecuta al crear el objeto.

## Crear una clase

```vb
Public Class Persona
    Public Property Nombre As String
    Public Property Edad As Integer

    Public Sub Saludar()
        Console.WriteLine("Hola, soy " & Nombre & " y tengo " & Edad & " años.")
    End Sub
End Class
```

## Usar la clase

```vb
Module Program
    Sub Main()
        Dim persona1 As New Persona()
        persona1.Nombre = "Ana"
        persona1.Edad = 28

        persona1.Saludar()
    End Sub
End Module
```

## Constructor

```vb
Public Class Persona
    Public Property Nombre As String
    Public Property Edad As Integer

    Public Sub New(nombre As String, edad As Integer)
        Me.Nombre = nombre
        Me.Edad = edad
    End Sub

    Public Sub Saludar()
        Console.WriteLine($"Hola, soy {Nombre} y tengo {Edad} años.")
    End Sub
End Class
```

Uso:

```vb
Module Program
    Sub Main()
        Dim persona1 As New Persona("Carlos", 35)
        persona1.Saludar()
    End Sub
End Module
```

## Encapsulamiento (idea básica)

El encapsulamiento consiste en controlar el acceso a los datos.

```vb
Public Class CuentaBancaria
    Private _saldo As Decimal

    Public ReadOnly Property Saldo As Decimal
        Get
            Return _saldo
        End Get
    End Property

    Public Sub New(saldoInicial As Decimal)
        If saldoInicial < 0 Then
            Throw New ArgumentException("El saldo inicial no puede ser negativo.")
        End If
        _saldo = saldoInicial
    End Sub

    Public Sub Depositar(monto As Decimal)
        If monto <= 0 Then
            Console.WriteLine("El monto debe ser mayor a cero.")
            Return
        End If
        _saldo += monto
    End Sub

    Public Sub Retirar(monto As Decimal)
        If monto <= 0 Then
            Console.WriteLine("El monto debe ser mayor a cero.")
            Return
        End If
        If monto > _saldo Then
            Console.WriteLine("Fondos insuficientes.")
            Return
        End If
        _saldo -= monto
    End Sub
End Class
```

Uso:

```vb
Module Program
    Sub Main()
        Dim cuenta As New CuentaBancaria(1000D)
        cuenta.Depositar(500D)
        cuenta.Retirar(200D)
        Console.WriteLine("Saldo actual: " & cuenta.Saldo)
    End Sub
End Module
```

## Métodos con valores de retorno

```vb
Public Class Rectangulo
    Public Property Base As Double
    Public Property Altura As Double

    Public Sub New(base As Double, altura As Double)
        Me.Base = base
        Me.Altura = altura
    End Sub

    Public Function CalcularArea() As Double
        Return Base * Altura
    End Function

    Public Function CalcularPerimetro() As Double
        Return 2 * (Base + Altura)
    End Function
End Class
```

## Listas de objetos

```vb
Imports System.Collections.Generic

Module Program
    Sub Main()
        Dim personas As New List(Of Persona)()

        personas.Add(New Persona("Ana", 28))
        personas.Add(New Persona("Luis", 32))
        personas.Add(New Persona("Marta", 24))

        For Each p As Persona In personas
            p.Saludar()
        Next
    End Sub
End Module
```

## Herencia (introducción)

La herencia permite crear una clase basada en otra.

```vb
Public Class Animal
    Public Property Nombre As String

    Public Sub New(nombre As String)
        Me.Nombre = nombre
    End Sub

    Public Overridable Sub HacerSonido()
        Console.WriteLine("El animal hace un sonido.")
    End Sub
End Class

Public Class Perro
    Inherits Animal

    Public Sub New(nombre As String)
        MyBase.New(nombre)
    End Sub

    Public Overrides Sub HacerSonido()
        Console.WriteLine(Nombre & " dice: Guau")
    End Sub
End Class
```

Uso:

```vb
Dim miPerro As New Perro("Firulais")
miPerro.HacerSonido()
```

## Ejercicios

1. Crea una clase `Producto` con propiedades `Nombre`, `Precio` y `Stock`.
2. Agrega un método que muestre la información del producto.
3. Crea una clase `Alumno` con nombre y una lista de calificaciones; agrega un método para calcular el promedio.
4. Crea una lista de productos y muestra solo los que tengan stock mayor a 0.

---

Siguiente: [Módulo 11: Proyecto final](11-proyecto-final.md)

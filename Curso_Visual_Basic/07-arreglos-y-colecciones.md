# Módulo 7: Arreglos y colecciones

## Arreglos

Un **arreglo** (array) almacena múltiples valores del mismo tipo.

### Declaración

```vb
Dim numeros(4) As Integer ' Índices de 0 a 4 (5 elementos)
```

También puedes inicializarlo directamente:

```vb
Dim frutas() As String = {"Manzana", "Banana", "Naranja"}
```

### Acceso a elementos

```vb
Dim frutas() As String = {"Manzana", "Banana", "Naranja"}

Console.WriteLine(frutas(0)) ' Manzana
frutas(1) = "Pera"
Console.WriteLine(frutas(1)) ' Pera
```

> Los índices en VB.NET comienzan en 0.

### Recorrer un arreglo

```vb
Dim numeros() As Integer = {10, 20, 30, 40}

For i As Integer = 0 To numeros.Length - 1
    Console.WriteLine("Índice " & i & ": " & numeros(i))
Next
```

Con `For Each`:

```vb
Dim numeros() As Integer = {10, 20, 30, 40}

For Each n As Integer In numeros
    Console.WriteLine(n)
Next
```

## Ejemplo: promedio de calificaciones

```vb
Module Program
    Sub Main()
        Dim calificaciones() As Double = {8.5, 9.0, 7.5, 10.0, 8.0}
        Dim suma As Double = 0

        For Each cal As Double In calificaciones
            suma += cal
        Next

        Dim promedio As Double = suma / calificaciones.Length
        Console.WriteLine("Promedio: " & promedio)
    End Sub
End Module
```

## Arreglos multidimensionales (matrices)

```vb
Dim matriz(1, 2) As Integer

matriz(0, 0) = 1
matriz(0, 1) = 2
matriz(0, 2) = 3
matriz(1, 0) = 4
matriz(1, 1) = 5
matriz(1, 2) = 6

For fila As Integer = 0 To 1
    For col As Integer = 0 To 2
        Console.Write(matriz(fila, col) & " ")
    Next
    Console.WriteLine()
Next
```

## Colecciones: `List(Of T)`

Los arreglos tienen tamaño fijo. Cuando necesitas una estructura dinámica, usa `List(Of T)`.

```vb
Imports System.Collections.Generic

Module Program
    Sub Main()
        Dim nombres As New List(Of String)()

        nombres.Add("Ana")
        nombres.Add("Luis")
        nombres.Add("María")

        nombres.Remove("Luis")

        Console.WriteLine("Cantidad: " & nombres.Count)

        For Each nombre As String In nombres
            Console.WriteLine(nombre)
        Next
    End Sub
End Module
```

### Métodos y propiedades útiles

- `Add(item)`: agrega un elemento.
- `Remove(item)`: elimina la primera coincidencia.
- `RemoveAt(index)`: elimina por índice.
- `Contains(item)`: verifica si existe.
- `Count`: cantidad de elementos.
- `Clear()`: vacía la lista.
- `Sort()`: ordena la lista.

## Diccionario: `Dictionary(Of TKey, TValue)`

Almacena pares clave-valor.

```vb
Imports System.Collections.Generic

Module Program
    Sub Main()
        Dim telefonos As New Dictionary(Of String, String)()

        telefonos.Add("Ana", "555-1234")
        telefonos.Add("Luis", "555-5678")

        Console.WriteLine("Teléfono de Ana: " & telefonos("Ana"))

        If telefonos.ContainsKey("Luis") Then
            Console.WriteLine("Luis está en la agenda.")
        End If

        For Each par In telefonos
            Console.WriteLine(par.Key & ": " & par.Value)
        Next
    End Sub
End Module
```

## ¿Cuándo usar cada uno?

- **Array:** tamaño fijo y conocido.
- **List(Of T):** lista dinámica de elementos del mismo tipo.
- **Dictionary(Of K, V):** búsqueda rápida por clave.

## Ejercicios

1. Crea un arreglo con 5 nombres y muéstralos en pantalla.
2. Pide 5 números, guárdalos en un arreglo y muestra el mayor.
3. Usa una `List(Of String)` para guardar tareas ingresadas por el usuario.
4. Crea un diccionario de productos y precios, y permite consultar el precio por nombre.

---

Siguiente: [Módulo 8: Manejo de errores](08-manejo-de-errores.md)

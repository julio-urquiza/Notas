# Módulo 7: Manejo de Excepciones

## Try-Catch-Finally

```csharp
try
{
    // Código que puede lanzar excepciones
    Console.Write("Ingresa un número: ");
    string? input = Console.ReadLine();
    int numero = int.Parse(input!);
    int resultado = 100 / numero;
    Console.WriteLine($"Resultado: {resultado}");
}
catch (DivideByZeroException ex)
{
    Console.WriteLine("Error: No se puede dividir por cero");
    Console.WriteLine($"Detalle: {ex.Message}");
}
catch (FormatException ex)
{
    Console.WriteLine("Error: El input no es un número válido");
    Console.WriteLine($"Detalle: {ex.Message}");
}
catch (Exception ex)
{
    // Captura cualquier otra excepción
    Console.WriteLine($"Error inesperado: {ex.Message}");
}
finally
{
    // Se ejecuta SIEMPRE (se haya lanzado excepción o no)
    Console.WriteLine("Operación completada");
}
```

## Excepciones comunes en .NET

| Excepción | Descripción |
|-----------|-------------|
| `ArgumentNullException` | Argumento es null cuando no debería |
| `ArgumentOutOfRangeException` | Argumento fuera del rango permitido |
| `ArgumentException` | Argumento inválido |
| `InvalidOperationException` | Operación no válida en el estado actual |
| `NotImplementedException` | Método no implementado |
| `NotSupportedException` | Operación no soportada |
| `KeyNotFoundException` | Clave no encontrada en diccionario |
| `IndexOutOfRangeException` | Índice fuera de rango |
| `FormatException` | Formato incorrecto |
| `OverflowException` | Desbordamiento numérico |
| `IOException` | Error de E/S |
| `UnauthorizedAccessException` | Sin permisos de acceso |

## Lanzar excepciones

```csharp
// Lanzar excepción
public void SetEdad(int edad)
{
    if (edad < 0 || edad > 150)
    {
        throw new ArgumentOutOfRangeException(
            nameof(edad), 
            edad, 
            "La edad debe estar entre 0 y 150"
        );
    }
    Edad = edad;
}

// Re-lanzar excepción (preserva stack trace)
try
{
    ProcesarPedido();
}
catch (Exception ex)
{
    Logger.LogError(ex, "Error al procesar pedido");
    throw;  // Re-lanza la misma excepción
}

// Lanzar excepción diferente
try
{
    ProcesarPedido();
}
catch (Exception ex)
{
    throw new InvalidOperationException(
        $"Error procesando pedido: {ex.Message}", 
        ex  // Excepción interna
    );
}
```

## Crear excepciones personalizadas

```csharp
// Excepción base
public class AppException : Exception
{
    public string CodigoError { get; }

    public AppException(string mensaje, string codigoError) 
        : base(mensaje)
    {
        CodigoError = codigoError;
    }

    public AppException(string mensaje, string codigoError, Exception inner)
        : base(mensaje, inner)
    {
        CodigoError = codigoError;
    }
}

// Excepciones específicas
public class ProductoNoEncontradoException : AppException
{
    public int ProductoId { get; }

    public ProductoNoEncontradoException(int productoId)
        : base($"Producto {productoId} no encontrado", "PROD_NOT_FOUND")
    {
        ProductoId = productoId;
    }
}

public class StockInsuficienteException : AppException
{
    public int StockDisponible { get; }
    public int StockSolicitado { get; }

    public StockInsuficienteException(int disponible, int solicitado)
        : base(
            $"Stock insuficiente. Disponible: {disponible}, Solicitado: {solicitado}",
            "STOCK_INSUFFICIENT")
    {
        StockDisponible = disponible;
        StockSolicitado = solicitado;
    }
}

// Uso
public Producto ObtenerProducto(int id)
{
    var producto = _repo.GetById(id);
    if (producto == null)
        throw new ProductoNoEncontradoException(id);
    return producto;
}
```

## When - Filtros de excepción

```csharp
try
{
    ProcesarPago(monto);
}
catch (PagoRechazadoException ex) when (ex.TipoError == TipoError.TarjetaVencida)
{
    Console.WriteLine("Tu tarjeta está vencida. Actualiza los datos de pago.");
}
catch (PagoRechazadoException ex) when (ex.TipoError == TipoError.FondosInsuficientes)
{
    Console.WriteLine("Fondos insuficientes en la tarjeta.");
}
catch (PagoRechazadoException ex)
{
    Console.WriteLine($"Error al procesar pago: {ex.Message}");
}
```

## Excepciones y Async/Await

```csharp
// Las excepciones en métodos async se capturan igual
public async Task<int> DividirAsync(int a, int b)
{
    await Task.Delay(100);
    
    if (b == 0)
        throw new DivideByZeroException("No se puede dividir por cero");
    
    return a / b;
}

// Captura
try
{
    int resultado = await DividirAsync(10, 0);
}
catch (DivideByZeroException ex)
{
    Console.WriteLine(ex.Message);
}
```

## Patron Result en lugar de excepciones

```csharp
// En vez de lanzar excepciones, usar Result<T>
public record Result<T>(bool EsExitoso, T? Valor, string? Error)
{
    public static Result<T> Exito(T valor) => new(true, valor, null);
    public static Result<T> Fallo(string error) => new(false, default, error);
    
    public Result<TOut> Map<TOut>(Func<T, TOut> map)
    {
        if (!EsExitoso) return Result<TOut>.Fallo(Error!);
        try
        {
            return Result<TOut>.Exito(map(Valor!));
        }
        catch (Exception ex)
        {
            return Result<TOut>.Fallo(ex.Message);
        }
    }
}

// Uso
public Result<int> Dividir(int a, int b)
{
    if (b == 0)
        return Result<int>.Fallo("No se puede dividir por cero");
    return Result<int>.Exito(a / b);
}

var resultado = Dividir(10, 0);
if (resultado.EsExitoso)
    Console.WriteLine($"Resultado: {resultado.Valor}");
else
    Console.WriteLine($"Error: {resultado.Error}");
```

## Dispose y using

```csharp
// using declaration (C# 8+)
public void LeerArchivo(string ruta)
{
    using var lector = new StreamReader(ruta);
    string contenido = lector.ReadToEnd();
    Console.WriteLine(contenido);
}  // Se dispose automáticamente al salir del scope

// using statement
public void EscribirArchivo(string ruta, string contenido)
{
    using (var escritor = new StreamWriter(ruta))
    {
        escritor.Write(contenido);
    }
}

// Implementar IDisposable
public class RecursoRecurso : IDisposable
{
    private bool _disposed = false;
    private readonly StreamWriter _escritor;

    public RecursoRecurso(string ruta)
    {
        _escritor = new StreamWriter(ruta);
    }

    public void Escribir(string texto)
    {
        if (_disposed)
            throw new ObjectDisposedException(nameof(RecursoRecurso));
        _escritor.WriteLine(texto);
    }

    public void Dispose()
    {
        Dispose(true);
        GC.SuppressFinalize(this);
    }

    protected virtual void Dispose(bool disposing)
    {
        if (!_disposed)
        {
            if (disposing)
            {
                _escritor?.Dispose();
            }
            _disposed = true;
        }
    }

    ~RecursoRecurso() => Dispose(false);
}
```

## Ejercicio 7.1

Crea un juego simple que:
1. Pida un número al usuario
2. Use try-catch para manejar entrada inválida
3. Use finally para mostrar un mensaje de despedida
4. Lance excepciones personalizadas para rangos inválidos

## Ejercicio 7.2

Implementa la interfaz `IDisposable` en una clase que maneje un recurso ficticio (por ejemplo, una conexión a base de datos simulada).

---

**Siguiente:** [Módulo 8: E/S de Archivos](08-archivos-io.md)

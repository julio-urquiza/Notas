# Módulo 9: Programación Asíncrona

## ¿Por qué async?

La programación asíncrona permite que el hilo principal no se bloquee durante operaciones de larga duración (E/S de red, archivos, bases de datos), mejorando la capacidad de respuesta de la aplicación.

## Task y async/await

```csharp
// Método asíncrono
public async Task<string> DescargarContenidoAsync(string url)
{
    using var client = new HttpClient();
    string contenido = await client.GetStringAsync(url);
    return contenido;
}

// Llamar método asíncrono
public async Task MostrarContenidoAsync()
{
    string contenido = await DescargarContenidoAsync("https://ejemplo.com");
    Console.WriteLine(contenido);
}

// Métodos async void (solo para eventos)
private async void Boton_Click(object sender, EventArgs e)
{
    await ProcesarAsync();
}
```

## Múltiples tareas concurrentes

```csharp
// Ejecutar tareas en paralelo
public async Task ProcesarMultiplesAsync()
{
    Task tarea1 = DescargarAsync("url1");
    Task tarea2 = DescargarAsync("url2");
    Task tarea3 = DescargarAsync("url3");

    // Esperar a que todas terminen
    await Task.WhenAll(tarea1, tarea2, tarea3);

    Console.WriteLine($"Resultado 1: {tarea1.Result}");
    Console.WriteLine($"Resultado 2: {tarea2.Result}");
    Console.WriteLine($"Resultado 3: {tarea3.Result}");
}

// Cuando cualquier tarea termine primero
public async Task<string> PrimeraTareaAsync()
{
    Task<string> tarea1 = DescargarAsync("url1");
    Task<string> tarea2 = DescargarAsync("url2");

    Task<string> ganadora = await Task.WhenAny(tarea1, tarea2);
    return ganadora.Result;
}

// Con resultados múltiples
public async Task<List<string>> DescargarVariasAsync(IEnumerable<string> urls)
{
    var tareas = urls.Select(url => DescargarAsync(url));
    string[] resultados = await Task.WhenAll(tareas);
    return resultados.ToList();
}
```

## Task.Run y Parallel

```csharp
// Ejecutar código en hilo del pool
public async Task EjecutarEnBackgroundAsync()
{
    await Task.Run(() =>
    {
        // Código que ejecuta en hilo separado
        Console.WriteLine($"Hilo: {Thread.CurrentThread.ManagedThreadId}");
        Thread.Sleep(2000);  // Simular trabajo pesado
    });
}

// Parallel.For y Parallel.ForEach
public void ProcesarEnParalelo()
{
    Parallel.For(0, 100, i =>
    {
        Console.WriteLine($"Procesando {i} en hilo {Thread.CurrentThread.ManagedThreadId}");
    });

    var elementos = Enumerable.Range(0, 100);
    Parallel.ForEach(elementos, elemento =>
    {
        Console.WriteLine($"Procesando {elemento}");
    });
}
```

## CancellationToken

```csharp
// Cancelar tareas
public async Task<long> DescargarAsync(string url, CancellationToken token)
{
    using var client = new HttpClient();
    
    // Configurar timeout con token
    using var cts = CancellationTokenSource.CreateLinkedTokenSource(token);
    cts.CancelAfter(TimeSpan.FromSeconds(30));
    
    var respuesta = await client.GetAsync(url, cts.Token);
    respuesta.EnsureSuccessStatusCode();
    
    return await respuesta.Content.ReadAsByteArrayAsync(token);
}

// Uso con Cancel
var cts = new CancellationTokenSource();

Task tarea = Task.Run(async () =>
{
    for (int i = 0; i < 100; i++)
    {
        cts.Token.ThrowIfCancellationRequested();
        Console.WriteLine($"Trabajando... {i}");
        await Task.Delay(100);
    }
}, cts.Token);

// Cancelar después de 3 segundos
cts.CancelAfter(3000);

try
{
    await tarea;
}
catch (OperationCanceledException)
{
    Console.WriteLine("Tarea cancelada");
}
```

## Patron producer-consumer

```csharp
using System.Collections.Concurrent;

// Cola concurrente para productor-consumidor
public class ProductorConsumidor<T>
{
    private readonly BlockingCollection<T> _cola = new();
    private readonly int _consumidores;

    public ProductorConsumidor(int consumidores)
    {
        _consumidores = consumidores;
    }

    public async Task ProducirAsync(Func<CancellationToken, Task<T>> productor, CancellationToken token)
    {
        await Task.Run(async () =>
        {
            while (!token.IsCancellationRequested)
            {
                T item = await productor(token);
                _cola.Add(item);
            }
        }, token);
    }

    public Task ConsumirAsync(Func<T, Task> consumidor, CancellationToken token)
    {
        var tareas = new Task[_consumidores];
        for (int i = 0; i < _consumidores; i++)
        {
            tareas[i] = Task.Run(async () =>
            {
                foreach (var item in _cola.GetConsumingEnumerable(token))
                {
                    await consumidor(item);
                }
            }, token);
        }
        return Task.WhenAll(tareas);
    }
}
```

## SemaphoreSlim (control de concurrencia)

```csharp
// Limitar concurrencia
public class ConectorAPI
{
    private readonly SemaphoreSlim _semaphore = new(5);  // Max 5 conexiones

    public async Task<string> ObtenerDatosAsync(string url)
    {
        await _semaphore.WaitAsync();
        try
        {
            using var client = new HttpClient();
            return await client.GetStringAsync(url);
        }
        finally
        {
            _semaphore.Release();
        }
    }
}

// Ejemplo: descargar max 5 archivos simultáneamente
var conector = new ConectorAPI();
var urls = Enumerable.Range(1, 20).Select(i => $"https://api.example.com/data/{i}");

var tareas = urls.Select(url => conector.ObtenerDatosAsync(url));
string[] resultados = await Task.WhenAll(tareas);
```

## ValueTask (para alto rendimiento)

```csharp
// ValueTask se usa cuando el resultado puede venir rápido
// (ejemplo: cache hit)
public async ValueTask<int> ObtenerValorAsync(int clave)
{
    if (_cache.TryGetValue(clave, out int valor))
    {
        return valor;  // Retorna sincrónicamente
    }

    // Solo si necesita operación async
    valor = await CalcularValorAsync(clave);
    _cache[clave] = valor;
    return valor;
}
```

## Mejores prácticas

```csharp
// ✅ Correcto
public async Task ProcesarAsync()
{
    await using var stream = new FileStream("archivo.txt", FileMode.Create);
    // ...
}

// ❌ Evitar
public async void NoHacerAsync()
{
    // async void solo para eventos
    await Task.Delay(100);
}

// ✅ Usar ConfigureAwait(false) en bibliotecas
public async Task<string> ObtenerAsync()
{
    return await _client.GetStringAsync(url).ConfigureAwait(false);
}

// ✅ Evitar .Result y .Wait() - causan deadlocks
// ❌ string resultado = ObtenerAsync().Result;
// ✅ string resultado = await ObtenerAsync();
```

## Ejercicio 9.1

Crea un descargador de archivos que:
1. Descargue 10 URLs simultáneas (max 3 a la vez)
2. Use CancellationToken para cancelar
3. Muestre progreso con porcentaje
4. Maneje errores de red

## Ejercicio 9.2

Implementa un productor-consumidor que simule:
1. Un productor que genere números del 1 al 100 cada 100ms
2. 3 consumidores que procesen los números
3. Cada consumidor imprima: `[Consumidor X] procesó el número Y`

---

**Siguiente:** [Módulo 10: Entity Framework Core](10-entity-framework.md)

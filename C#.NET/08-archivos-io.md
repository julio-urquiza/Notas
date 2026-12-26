# Módulo 8: E/S de Archivos

## Namespace System.IO

```csharp
using System.IO;
```

## Clase File (operaciones estáticas)

```csharp
// Verificar existencia
bool existe = File.Exists("archivo.txt");

// Crear archivo vacío
File.Create("nuevo.txt").Dispose();

// Eliminar
File.Delete("archivo.txt");

// Copiar
File.Copy("origen.txt", "destino.txt");
File.Copy("origen.txt", "destino.txt", sobreescribir: true);

// Mover
File.Move("origen.txt", "destino.txt");

// Información
FileInfo info = new FileInfo("archivo.txt");
long tamanho = info.Length;
DateTime modificado = info.LastWriteTime;

// Leer todo el contenido
string contenido = File.ReadAllText("archivo.txt");
string[] lineas = File.ReadAllLines("archivo.txt");
byte[] bytes = File.ReadAllBytes("archivo.txt");

// Escribir contenido
File.WriteAllText("archivo.txt", "Hola Mundo");
File.WriteAllLines("archivo.txt", new[] { "Línea 1", "Línea 2" });
File.WriteAllBytes("archivo.txt", bytes);

// Agregar al final
File.AppendAllText("archivo.txt", "\nNueva línea");
File.AppendAllLines("archivo.txt", new[] { "Otra línea" });
```

## Clase StreamReader / StreamWriter

```csharp
// Leer archivo línea por línea
using (var lector = new StreamReader("archivo.txt"))
{
    string? linea;
    while ((linea = lector.ReadLine()) != null)
    {
        Console.WriteLine(linea);
    }
}

// Leer todo de una vez
using (var lector = new StreamReader("archivo.txt"))
{
    string contenido = lector.ReadToEnd();
}

// Leer caracteres específicos
using (var lector = new StreamReader("archivo.txt"))
{
    char[] buffer = new char[1024];
    int caracteresLeidos = lector.Read(buffer, 0, buffer.Length);
}

// Escribir archivo
using (var escritor = new StreamWriter("archivo.txt"))
{
    escritor.WriteLine("Primera línea");
    escritor.WriteLine("Segunda línea");
    escritor.Write("Sin salto de línea");
}

// Añadir al final (append: true)
using (var escritor = new StreamWriter("archivo.txt", append: true))
{
    escritor.WriteLine("Línea añadida");
}

// Con codificación específica
using (var escritor = new StreamWriter("archivo.txt", false, Encoding.UTF8))
{
    escritor.WriteLine("Texto con tildes: áéíóú");
}
```

## Clase FileStream

```csharp
// Lectura y escritura de bytes
using (var stream = new FileStream("datos.bin", FileMode.Create))
{
    byte[] datos = { 0x48, 0x6F, 0x6C, 0x61 };  // "Hola"
    stream.Write(datos, 0, datos.Length);
}

// Lectura
using (var stream = new FileStream("datos.bin", FileMode.Open))
{
    byte[] buffer = new byte[stream.Length];
    stream.Read(buffer, 0, buffer.Length);
}
```

## Operaciones asíncronas con archivos

```csharp
// Lectura asíncrona
public async Task<string> LeerArchivoAsync(string ruta)
{
    using var lector = new StreamReader(ruta);
    return await lector.ReadToEndAsync();
}

// Escritura asíncrona
public async Task EscribirArchivoAsync(string ruta, string contenido)
{
    using var escritor = new StreamWriter(ruta);
    await escritor.WriteAsync(contenido);
}

// Lectura asíncrona línea por línea
public async Task ProcesarArchivoAsync(string ruta)
{
    using var lector = new StreamReader(ruta);
    string? linea;
    while ((linea = await lector.ReadLineAsync()) != null)
    {
        await Task.Delay(10);  // Simular procesamiento
        Console.WriteLine(linea);
    }
}
```

## Directorios

```csharp
// Crear directorio
Directory.CreateDirectory("carpeta/subcarpeta");

// Verificar
bool existe = Directory.Exists("carpeta");

// Eliminar (recursivo)
Directory.Delete("carpeta", recursive: true);

// Listar archivos
string[] archivos = Directory.GetFiles("carpeta");
string[] archivosTxt = Directory.GetFiles("carpeta", "*.txt");
string[] archivosConRuta = Directory.GetFiles("carpeta", "*.txt", SearchOption.AllDirectories);

// Listar directorios
string[] subdirectorios = Directory.GetDirectories("carpeta");

// Información
DirectoryInfo info = new DirectoryInfo("carpeta");
DateTime creado = info.CreationTime;
FileInfo[] archivosInfo = info.GetFiles();
```

## Clase Path

```csharp
// Combinar rutas
string ruta = Path.Combine("carpeta", "subcarpeta", "archivo.txt");

// Obtener partes
string nombre = Path.GetFileName("c:/docs/archivo.txt");        // "archivo.txt"
string nombreSinExt = Path.GetFileNameWithoutExtension("archivo.txt"); // "archivo"
string extension = Path.GetExtension("archivo.txt");              // ".txt"
string directorio = Path.GetDirectoryName("c:/docs/archivo.txt"); // "c:/docs"
string absoluto = Path.GetFullPath("archivo.txt");

// Cambiar extensión
string nuevaRuta = Path.ChangeExtension("archivo.txt", ".csv");

// Nombre temporal
string temp = Path.GetTempFileName();  // Archivo temporal único
```

## Archivos Temporales

```csharp
// Crear archivo temporal y trabajar con él
string rutaTemp = Path.GetTempFileName();
try
{
    File.WriteAllText(rutaTemp, "Datos temporales");
    // Procesar...
}
finally
{
    File.Delete(rutaTemp);
}

// Directorio temporal
string dirTemp = Path.GetTempPath();
```

## Serialización con JSON

```csharp
// Necesitas: dotnet add package System.Text.Json

using System.Text.Json;

public class Producto
{
    public int Id { get; set; }
    public string Nombre { get; set; } = string.Empty;
    public decimal Precio { get; set; }
}

// Serializar a JSON
var producto = new Producto { Id = 1, Nombre = "Laptop", Precio = 999.99m };
string json = JsonSerializer.Serialize(producto);
File.WriteAllText("producto.json", json);

// Deserializar desde JSON
string jsonLeido = File.ReadAllText("producto.json");
var productoLeido = JsonSerializer.Deserialize<Producto>(jsonLeido);

// Opciones de serialización
var opciones = new JsonSerializerOptions
{
    WriteIndented = true,  // JSON formateado
    PropertyNamingPolicy = JsonNamingPolicy.CamelCase
};

string jsonFormateado = JsonSerializer.Serialize(producto, opciones);
Console.WriteLine(jsonFormateado);
```

## Ejercicio 8.1

Crea un programa que:
1. Pida al usuario nombres y los guarde en un archivo
2. Lea el archivo y muestre todos los nombres
3. Per buscar un nombre en el archivo
4. Calcule el número de líneas del archivo

## Ejercicio 8.2

Crea un gestor de notas simple que:
1. Guarde notas en un archivo JSON
2. Permita agregar, eliminar y listar notas
3. Use las clases `File`, `Path` y `System.Text.Json`

---

**Siguiente:** [Módulo 9: Programación Asíncrona](09-asincronia.md)

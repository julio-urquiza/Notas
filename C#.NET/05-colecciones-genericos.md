# Módulo 5: Colecciones y Genéricos

## Arrays

```csharp
// Declaración e inicialización
int[] numeros = { 1, 2, 3, 4, 5 };
string[] nombres = new string[3];  // Array de 3 elementos

// Acceso y modificación
Console.WriteLine(numeros[0]);     // 1
numeros[2] = 10;

// Propiedades y métodos
numeros.Length     // 5
Array.Sort(numeros);
Array.Reverse(numeros);
Array.IndexOf(numeros, 3);

// Arrays multidimensionales
int[,] matriz = {
    { 1, 2, 3 },
    { 4, 5, 6 }
};
Console.WriteLine(matriz[1, 2]);  // 6

// Arrays jagged (arreglos de arreglos)
int[][] jagged = new int[3][];
jagged[0] = new int[] { 1, 2 };
jagged[1] = new int[] { 3, 4, 5 };
jagged[2] = new int[] { 6 };

// Inicialización con rangos
int[] diezPrimeros = Enumerable.Range(1, 10).ToArray();
int[] todosCeros = new int[10];  // [0, 0, 0, ...]
```

## List<T>

```csharp
// Crear lista
List<int> numeros = new List<int>();
List<string> nombres = new List<string> { "Ana", "Bob", "Carlos" };

// Agregar
numeros.Add(1);
numeros.AddRange(new[] { 2, 3, 4 });
numeros.Insert(0, 0);  // Insertar en posición

// Eliminar
numeros.Remove(3);          // Primera ocurrencia de 3
numeros.RemoveAt(0);        // Por índice
numeros.RemoveAll(x => x > 5);  // Por condición

// Consultar
numeros.Count           // Cantidad de elementos
numeros.Contains(5)     // true/false
numeros.IndexOf(3)      // Índice o -1
numeros.Find(x => x > 3)      // Primer elemento que cumple
numeros.FindAll(x => x > 3)   // Todos los que cumplen
numeros.FindIndex(x => x > 3) // Índice del primero

// Ordenar
numeros.Sort();                    // Ascendente
numeros.Sort((a, b) => b.CompareTo(a));  // Descendente
numeros.Reverse();

// Convertir
int[] array = numeros.ToArray();
List<int> otraLista = array.ToList();

// Rango y porción
var porcion = numeros.GetRange(1, 3);  // Desde índice 1, tomar 3
```

## Dictionary<TKey, TValue>

```csharp
// Crear diccionario
var personas = new Dictionary<string, int>
{
    { "Ana", 25 },
    { "Bob", 30 },
    { "Carlos", 35 }
};

// Agregar
personas["Diana"] = 28;
personas.Add("Eve", 22);

// Acceder
int edadAna = personas["Ana"];

// Verificar existencia
if (personas.ContainsKey("Ana"))
{
    Console.WriteLine(personas["Ana"]);
}

if (personas.TryGetValue("Bob", out int edadBob))
{
    Console.WriteLine($"Edad de Bob: {edadBob}");
}

// Eliminar
personas.Remove("Eve");

// Iterar
foreach (var kvp in personas)
{
    Console.WriteLine($"{kvp.Key}: {kvp.Value}");
}

// Solo claves o valores
IEnumerable<string> claves = personas.Keys;
IEnumerable<int> valores = personas.Values;

// Agregar si no existe
personas.TryAdd("Frank", 40);
```

## Queue<T> y Stack<T>

```csharp
// Queue - FIFO (First In, First Out)
var cola = new Queue<string>();
cola.Enqueue("Primero");
cola.Enqueue("Segundo");
cola.Enqueue("Tercero");

string primero = cola.Dequeue();  // "Primero"
string siguiente = cola.Peek();   // "Segundo" (sin remover)

// Stack - LIFO (Last In, First Out)
var pila = new Stack<string>();
pila.Push("Primero");
pila.Push("Segundo");
pila.Push("Tercero");

string ultimo = pila.Pop();     // "Tercero"
string cima = pila.Peek();     // "Segundo"
```

## HashSet<T>

```csharp
// Colección de elementos únicos
var conjunto = new HashSet<int> { 1, 2, 3, 3, 4 };
Console.WriteLine(conjunto.Count);  // 4 (sin duplicados)

// Operaciones de conjuntos
var conjuntoA = new HashSet<int> { 1, 2, 3, 4 };
var conjuntoB = new HashSet<int> { 3, 4, 5, 6 };

conjuntoA.UnionWith(conjuntoB);         // {1, 2, 3, 4, 5, 6}
conjuntoA.IntersectWith(conjuntoB);     // {3, 4}
conjuntoA.ExceptWith(conjuntoB);        // {1, 2}
conjuntoA.SymmetricExceptWith(conjuntoB); // {1, 2, 5, 6}

// Verificar
conjuntoA.Contains(3);  // true
```

## Genéricos

```csharp
// Método genérico
public static void Intercambiar<T>(ref T a, ref T b)
{
    T temp = a;
    a = b;
    b = temp;
}

int x = 5, y = 10;
Intercambiar(ref x, ref y);
Console.WriteLine($"{x}, {y}");  // 10, 5

// Clase genérica
public class Repositorio<T> where T : class
{
    private readonly List<T> _elementos = new();

    public void Agregar(T elemento) => _elementos.Add(elemento);
    public T? ObtenerPorIndice(int indice) => 
        indice >= 0 && indice < _elementos.Count ? _elementos[indice] : null;
    public IEnumerable<T> ObtenerTodos() => _elementos.AsReadOnly();
}

// Restricciones de genéricos
public class Procesador<T> where T : IComparable<T>, new()
{
    // where T : class           - Tipo referencia
    // where T : struct          - Tipo valor
    // where T : notnull         - No nullable
    // where T : new()           - Constructor sin parámetros
    // where T : IComparable<T>  - Implementa interfaz
    // where T : BaseClass       - Hereda de clase
}

// Genéricos con restricción de enum
public static T ObtenerEnumAleatorio<T>() where T : struct, Enum
{
    var valores = Enum.GetValues<T>();
    return valores[new Random().Next(valores.Length)];
}
```

## Tuples y Colecciones de Tuplas

```csharp
// Tuplas como retorno
(List<int> pares, List<int> impares) SepararParesImpares(int[] numeros)
{
    var pares = new List<int>();
    var impares = new List<int>();
    
    foreach (int n in numeros)
    {
        if (n % 2 == 0) pares.Add(n);
        else impares.Add(n);
    }
    
    return (pares, impares);
}

var (pares, impares) = SepararParesImpares(new[] { 1, 2, 3, 4, 5, 6 });
Console.WriteLine($"Pares: {string.Join(", ", pares)}");   // 2, 4, 6
Console.WriteLine($"Impares: {string.Join(", ", impares)}"); // 1, 3, 5
```

## Colecciones Immutable (System.Collections.Immutable)

```csharp
using System.Collections.Immutable;

// Listas inmutables
var lista = ImmutableList.Create(1, 2, 3);
var nuevaLista = lista.Add(4);  // Crea nueva lista, original sin cambios
var otraLista = lista.Remove(2);

// Diccionarios inmutables
var diccionario = ImmutableDictionary.Create<string, int>();
var nuevoDiccionario = diccionario.Add("Ana", 25);
```

## Ejercicio 5.1

Crea un programa que:
1. Use un `Dictionary<string, List<int>>` para almacenar calificaciones de estudiantes
2. Calcule el promedio de cada estudiante
3. Encuentre al estudiante con mayor promedio

```csharp
var calificaciones = new Dictionary<string, List<int>>
{
    { "Ana", new List<int> { 90, 85, 92 } },
    { "Bob", new List<int> { 78, 82, 88 } },
    // ...
};
```

## Ejercicio 5.2

Implementa una clase genérica `Pila<T>` que:
1. Internamente use un array
2. Soporte operaciones `Push`, `Pop`, `Peek`
3. Sea dinámicamente redimensionable

---

**Siguiente:** [Módulo 6: LINQ](06-linq.md)

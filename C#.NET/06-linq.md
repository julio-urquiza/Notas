# Módulo 6: LINQ

## ¿Qué es LINQ?

LINQ (Language Integrated Query) permite consultar colecciones de forma declarativa, similar a SQL pero integrado en C#.

```csharp
// Datos de ejemplo
var personas = new List<Persona>
{
    new("Ana", 25, "ana@email.com", "Buenos Aires"),
    new("Bob", 30, "bob@email.com", "Córdoba"),
    new("Carlos", 35, "carlos@email.com", "Buenos Aires"),
    new("Diana", 28, "diana@email.com", "Rosario"),
    new("Eve", 22, "eve@email.com", "Córdoba")
};

record Persona(string Nombre, int Edad, string Email, string Ciudad);
```

## Sintaxis de Consulta (Query Syntax)

```csharp
// Similar a SQL
IEnumerable<Persona> mayoresDe25 = 
    from p in personas
    where p.Edad > 25
    select p;

// Ordenar
var ordenados = 
    from p in personas
    orderby p.Nombre
    select p;

// Agrupar
var porCiudad = 
    from p in personas
    group p by p.Ciudad into grupo
    select new { Ciudad = grupo.Key, Personas = grupo.ToList() };
```

## Sintaxis de Métodos (Method Syntax) - Más común

```csharp
// Filtrar
var mayoresDe25 = personas.Where(p => p.Edad > 25);

// Seleccionar (proyección)
var nombres = personas.Select(p => p.Nombre);
var nombresYEdades = personas.Select(p => new { p.Nombre, p.Edad });

// Ordenar
var ordenadosPorEdad = personas.OrderBy(p => p.Edad);
var ordenadosDesc = personas.OrderByDescending(p => p.Edad);
var多重Orden = personas.OrderBy(p => p.Ciudad).ThenBy(p => p.Nombre);

// Primero / Último
var primero = personas.First();                          // Excepción si vacío
var primeroOpcional = personas.FirstOrDefault();          // null si vacío
var primeroCondicional = personas.First(p => p.Edad > 20);
var ultimo = personas.Last();
var ultimoOpcional = personas.LastOrDefault();

// Elemento único
var unico = personas.Single(p => p.Nombre == "Ana");      // Excepción si != 1
var unicoOpcional = personas.SingleOrDefault(p => p.Nombre == "X");  // null si 0

// Tomar / Saltar
var primeros3 = personas.Take(3);
var ultimos2 = personas.TakeLast(2);
var saltar2 = personas.Skip(2);
var tomarMientras = personas.TakeWhile(p => p.Edad < 30);

// Contar
int total = personas.Count();
int totalFiltrados = personas.Count(p => p.Edad > 25);
bool existe = personas.Any(p => p.Nombre == "Ana");
bool todosMayores = personas.All(p => p.Edad > 18);

// Min / Max / Sum / Average
int edadMinima = personas.Min(p => p.Edad);
int edadMaxima = personas.Max(p => p.Edad);
double edadPromedio = personas.Average(p => p.Edad);
int sumaEdades = personas.Sum(p => p.Edad);

// Distinct
var ciudades = personas.Select(p => p.Ciudad).Distinct();

// Agregar
var listaDeNombres = personas.Select(p => p.Nombre).ToList();
var arrayDeNombres = personas.Select(p => p.Nombre).ToArray();
varHashSet = personas.Select(p => p.Ciudad).ToHashSet();
var diccionario = personas.ToDictionary(p => p.Nombre, p => p.Edad);

// Concatenar
var grupo1 = personas.Take(2);
var grupo2 = personas.Skip(3);
var todos = grupo1.Concat(grupo2);

// Zip (combinar secuencias)
var nombres2 = new[] { "Ana", "Bob", "Carlos" };
var edades2 = new[] { 25, 30, 35 };
var combinados = nombres2.Zip(edades2, (n, e) => new { Nombre = n, Edad = e });
```

## Operaciones de Conjunto

```csharp
var lista1 = new[] { 1, 2, 3, 4, 5 };
var lista2 = new[] { 4, 5, 6, 7, 8 };

var union = lista1.Union(lista2);                    // {1,2,3,4,5,6,7,8}
var interseccion = lista1.Intersect(lista2);         // {4,5}
var diferencia = lista1.Except(lista2);              // {1,2,3}
var diferenciaSimetrica = lista1.Except(lista2)
    .Union(lista2.Except(lista1));                   // {1,2,3,6,7,8}
```

## GroupBy y ToLookup

```csharp
// GroupBy - Agrupar
var porCiudad = personas.GroupBy(p => p.Ciudad);
foreach (var grupo in porCiudad)
{
    Console.WriteLine($"Ciudad: {grupo.Key}");
    foreach (var persona in grupo)
    {
        Console.WriteLine($"  - {persona.Nombre}");
    }
}

// GroupBy con proyección
var resumenPorCiudad = personas
    .GroupBy(p => p.Ciudad)
    .Select(g => new 
    { 
        Ciudad = g.Key, 
        Cantidad = g.Count(), 
        EdadPromedio = g.Average(p => p.Edad) 
    });

// ToLookup (similar a GroupBy pero es un diccionario)
var lookup = personas.ToLookup(p => p.Ciudad);
var personasCba = lookup["Córdoba"].ToList();
```

## SelectMany (Aplanar colecciones)

```csharp
var personasConHijos = new[]
{
    new { Nombre = "Ana", Hijos = new[] { "Luis", "Sofia" } },
    new { Nombre = "Bob", Hijos = new[] { "Pedro" } },
    new { Nombre = "Carlos", Hijos = Array.Empty<string>() }
};

// Sin SelectMany: colección anidada
IEnumerable<IEnumerable<string>> anidado = 
    personasConHijos.Select(p => p.Hijos);

// Con SelectMany: aplanado
IEnumerable<string> todosLosHijos = 
    personasConHijos.SelectMany(p => p.Hijos);
// { "Luis", "Sofia", "Pedro" }

// Con índice
var todosLosHijosConPadre = personasConHijos
    .SelectMany(p => p.Hijos, (padre, hijo) => new { Padre = padre.Nombre, Hijo = hijo });
```

## Consultas Complejas

```csharp
var productos = new List<Producto>
{
    new(1, "Laptop", "Electrónica", 999.99m, 10),
    new(2, "Mouse", "Electrónica", 29.99m, 50),
    new(3, "Teclado", "Electrónica", 79.99m, 30),
    new(4, "Mesa", "Muebles", 299.99m, 5),
    new(5, "Silla", "Muebles", 149.99m, 15),
    new(6, "Cuadro", "Decoración", 49.99m, 20)
};

record Producto(int Id, string Nombre, string Categoria, decimal Precio, int Stock);

// Consulta compleja
var reporte = productos
    .Where(p => p.Stock > 0 && p.Precio < 500)
    .GroupBy(p => p.Categoria)
    .Select(g => new
    {
        Categoria = g.Key,
        TotalProductos = g.Count(),
        ValorInventario = g.Sum(p => p.Precio * p.Stock),
        ProductoMasCaro = g.OrderByDescending(p => p.Precio).First()
    })
    .OrderByDescending(r => r.ValorInventario);
```

## Let e Into (Query Syntax)

```csharp
// let - Crear variable temporal
var resultado = 
    from p in personas
    let nombreCompleto = $"{p.Nombre} ({p.Ciudad})"
    let antiguedad = DateTime.Now.Year - 2020
    where p.Edad > 25
    select new { nombreCompleto, antiguedad };

// into - Continuar consulta después de group by
var resumen = 
    from p in personas
    group p by p.Ciudad into g
    where g.Count() > 1
    orderby g.Key
    select new { Ciudad = g.Key, Total = g.Count() };
```

## Ejercicio 6.1

Dada una lista de pedidos:
```csharp
var pedidos = new List<Pedido>
{
    new(1, "Ana", "Laptop", 999.99m, DateTime.Now.AddDays(-5)),
    new(2, "Bob", "Mouse", 29.99m, DateTime.Now.AddDays(-3)),
    new(3, "Ana", "Teclado", 79.99m, DateTime.Now.AddDays(-1)),
    new(4, "Carlos", "Monitor", 499.99m, DateTime.Now.AddDays(-7)),
    new(5, "Bob", "Webcam", 89.99m, DateTime.Now)
};

record Pedido(int Id, string Cliente, string Producto, decimal Total, DateTime Fecha);
```

Resuelve:
1. Total gastado por cliente
2. Producto más caro
3. Pedidos de los últimos 3 días
4. Cliente con más pedidos
5. Promedio de gasto por cliente

---

**Siguiente:** [Módulo 7: Manejo de Excepciones](07-excepciones.md)

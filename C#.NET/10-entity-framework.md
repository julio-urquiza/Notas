# Módulo 10: Entity Framework Core

## ¿Qué es EF Core?

Entity Framework Core es un ORM (Object-Relational Mapper) que permite trabajar con bases de datos usando objetos C# en lugar de escribir SQL directamente.

## Instalación

```bash
# CLI
dotnet add package Microsoft.EntityFrameworkCore.SqlServer
dotnet add package Microsoft.EntityFrameworkCore.Tools

# Para desarrollo
dotnet add package Microsoft.EntityFrameworkCore.Design

# Para SQLite (opcional)
dotnet add package Microsoft.EntityFrameworkCore.Sqlite
```

## Modelos de datos

```csharp
// Modelo simple
public class Producto
{
    public int Id { get; set; }
    public string Nombre { get; set; } = string.Empty;
    public string? Descripcion { get; set; }
    public decimal Precio { get; set; }
    public int Stock { get; set; }
    public bool Activo { get; set; } = true;
    public DateTime FechaCreacion { get; set; } = DateTime.Now;

    // Relaciones
    public int CategoriaId { get; set; }
    public virtual Categoria Categoria { get; set; } = null!;

    public virtual ICollection<DetallePedido> DetallesPedido { get; set; } = new List<DetallePedido>();
}

public class Categoria
{
    public int Id { get; set; }
    public string Nombre { get; set; } = string.Empty;

    public virtual ICollection<Producto> Productos { get; set; } = new List<Producto>();
}

// Modelo con clave compuesta
public class DetallePedido
{
    public int PedidoId { get; set; }
    public int ProductoId { get; set; }
    public int Cantidad { get; set; }
    public decimal PrecioUnitario { get; set; }

    public virtual Pedido Pedido { get; set; } = null!;
    public virtual Producto Producto { get; set; } = null!;
}

public class Pedido
{
    public int Id { get; set; }
    public DateTime Fecha { get; set; }
    public string Estado { get; set; } = "Pendiente";

    public int ClienteId { get; set; }
    public virtual Cliente Cliente { get; set; } = null!;

    public virtual ICollection<DetallePedido> Detalles { get; set; } = new List<DetallePedido>();
}

public class Cliente
{
    public int Id { get; set; }
    public string Nombre { get; set; } = string.Empty;
    public string Email { get; set; } = string.Empty;

    public virtual ICollection<Pedido> Pedidos { get; set; } = new List<Pedido>();
}
```

## DbContext

```csharp
using Microsoft.EntityFrameworkCore;

public class TiendaContext : DbContext
{
    public DbSet<Producto> Productos { get; set; }
    public DbSet<Categoria> Categorias { get; set; }
    public DbSet<Pedido> Pedidos { get; set; }
    public DbSet<Cliente> Clientes { get; set; }
    public DbSet<DetallePedido> DetallesPedido { get; set; }

    protected override void OnConfiguring(DbContextOptionsBuilder optionsBuilder)
    {
        if (!optionsBuilder.IsConfigured)
        {
            optionsBuilder.UseSqlServer(
                "Server=(localdb)\\mssqllocaldb;Database=TiendaDB;Trusted_Connection=True;");
        }
    }

    protected override void OnModelCreating(ModelBuilder modelBuilder)
    {
        // Configuración Fluent API
        modelBuilder.Entity<DetallePedido>()
            .HasKey(d => new { d.PedidoId, d.ProductoId });  // Clave compuesta

        modelBuilder.Entity<Producto>()
            .Property(p => p.Precio)
            .HasColumnType("decimal(18,2)");

        modelBuilder.Entity<Cliente>()
            .HasIndex(c => c.Email)
            .IsUnique();

        // Datos semilla
        modelBuilder.Entity<Categoria>().HasData(
            new Categoria { Id = 1, Nombre = "Electrónica" },
            new Categoria { Id = 2, Nombre = "Ropa" },
            new Categoria { Id = 3, Nombre = "Hogar" }
        );
    }
}
```

## Configuración con DI (Dependency Injection)

```csharp
// En Program.cs
var builder = WebApplication.CreateBuilder(args);

builder.Services.AddDbContext<TiendaContext>(options =>
    options.UseSqlServer(
        builder.Configuration.GetConnectionString("TiendaDB")));

var app = builder.Build();
```

## Migraciones

```bash
# Crear migración
dotnet ef migrations add InitialCreate

# Aplicar migración
dotnet ef database update

# Eliminar última migración
dotnet ef migrations remove

# Generar script SQL
dotnet ef migrations script
```

## CRUD con EF Core

```csharp
// Crear
public async Task<Producto> CrearProductoAsync(Producto producto)
{
    using var context = new TiendaContext();
    context.Productos.Add(producto);
    await context.SaveChangesAsync();
    return producto;  // Incluye el Id generado
}

// Crear múltiples
public async Task CrearProductosAsync(IEnumerable<Producto> productos)
{
    using var context = new TiendaContext();
    await context.Productos.AddRangeAsync(productos);
    await context.SaveChangesAsync();
}

// Leer
public async Task<Producto?> ObtenerProductoAsync(int id)
{
    using var context = new TiendaContext();
    return await context.Productos.FindAsync(id);
}

public async Task<List<Producto>> ObtenerProductosAsync()
{
    using var context = new TiendaContext();
    return await context.Productos
        .Include(p => p.Categoria)  // Eager loading
        .Where(p => p.Activo)
        .OrderBy(p => p.Nombre)
        .ToListAsync();
}

// Leer con proyección (más eficiente)
public async Task<List<ProductoResumen>> ObtenerResumenAsync()
{
    using var context = new TiendaContext();
    return await context.Productos
        .Select(p => new ProductoResumen
        {
            Id = p.Id,
            Nombre = p.Nombre,
            Precio = p.Precio
        })
        .ToListAsync();
}

// Actualizar
public async Task ActualizarProductoAsync(Producto producto)
{
    using var context = new TiendaContext();
    context.Productos.Update(producto);
    await context.SaveChangesAsync();
}

// Actualizar solo propiedades específicas
public async Task ActualizarStockAsync(int productoId, int nuevoStock)
{
    using var context = new TiendaContext();
    var producto = await context.Productos.FindAsync(productoId);
    if (producto != null)
    {
        producto.Stock = nuevoStock;
        await context.SaveChangesAsync();
    }
}

// Eliminar
public async Task EliminarProductoAsync(int id)
{
    using var context = new TiendaContext();
    var producto = await context.Productos.FindAsync(id);
    if (producto != null)
    {
        context.Productos.Remove(producto);
        await context.SaveChangesAsync();
    }
}

// Eliminar en cascada
public async Task EliminarClienteAsync(int clienteId)
{
    using var context = new TiendaContext();
    var cliente = await context.Clientes
        .Include(c => c.Pedidos)
        .FirstOrDefaultAsync(c => c.Id == clienteId);
    
    if (cliente != null)
    {
        context.Clientes.Remove(cliente);
        await context.SaveChangesAsync();
    }
}
```

## Consultas avanzadas

```csharp
// Join explícito
public async Task<List<dynamic>> ProductosPorCategoriaAsync()
{
    using var context = new TiendaContext();
    return await context.Productos
        .Join(context.Categorias,
            p => p.CategoriaId,
            c => c.Id,
            (p, c) => new { Producto = p, Categoria = c.Nombre })
        .ToListAsync();
}

// GroupBy
public async Task<List<dynamic>> ResumenPorCategoriaAsync()
{
    using var context = new TiendaContext();
    return await context.Productos
        .GroupBy(p => p.Categoria.Nombre)
        .Select(g => new
        {
            Categoria = g.Key,
            Cantidad = g.Count(),
            PrecioPromedio = g.Average(p => p.Precio),
            StockTotal = g.Sum(p => p.Stock)
        })
        .ToListAsync();
}

// Raw SQL
public async Task<List<Producto>> BuscarProductosAsync(string busqueda)
{
    using var context = new TiendaContext();
    return await context.Productos
        .FromSqlRaw("SELECT * FROM Productos WHERE Nombre LIKE {0}", $"%{busqueda}%")
        .ToListAsync();
}

// Transacciones
public async Task TransferirStockAsync(int origenId, int destinoId, int cantidad)
{
    using var context = new TiendaContext();
    using var transaction = await context.Database.BeginTransactionAsync();
    
    try
    {
        var origen = await context.Productos.FindAsync(origenId);
        var destino = await context.Productos.FindAsync(destinoId);
        
        origen!.Stock -= cantidad;
        destino!.Stock += cantidad;
        
        await context.SaveChangesAsync();
        await transaction.CommitAsync();
    }
    catch
    {
        await transaction.RollbackAsync();
        throw;
    }
}
```

## Ejercicio 10.1

Crea un sistema de biblioteca con:
1. Modelos: Libro, Autor, Prestamo, Socio
2. Configurar relaciones y datos semilla
3. Implementar CRUD completo
4. Consultas: libros disponibles, historial de préstamos por socio

---

**Siguiente:** [Módulo 11: ASP.NET Core Web API](11-aspnet-core.md)

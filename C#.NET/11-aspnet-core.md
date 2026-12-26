# Módulo 11: ASP.NET Core Web API

## Crear un proyecto

```bash
dotnet new webapi -n MiAPI
cd MiAPI
dotnet add package Microsoft.EntityFrameworkCore.SqlServer
dotnet add package Microsoft.EntityFrameworkCore.Design
```

## Estructura del proyecto

```
MiAPI/
├── Controllers/           # Endpoints
├── Models/               # Modelos de datos
├── Data/                 # DbContext
├── DTOs/                 # Data Transfer Objects
├── Services/             # Lógica de negocio
├── Program.cs            # Configuración
└── appsettings.json      # Configuración
```

## Configuración básica (Program.cs)

```csharp
using Microsoft.EntityFrameworkCore;
using MiAPI.Data;

var builder = WebApplication.CreateBuilder(args);

// Servicios
builder.Services.AddControllers();
builder.Services.AddEndpointsApiExplorer();
builder.Services.AddSwaggerGen();

// EF Core
builder.Services.AddDbContext<TiendaContext>(options =>
    options.UseSqlServer(
        builder.Configuration.GetConnectionString("DefaultConnection")));

// CORS
builder.Services.AddCors(options =>
{
    options.AddPolicy("AllowAll", policy =>
        policy.AllowAnyOrigin()
              .AllowAnyMethod()
              .AllowAnyHeader());
});

var app = builder.Build();

// Middleware
if (app.Environment.IsDevelopment())
{
    app.UseSwagger();
    app.UseSwaggerUI();
}

app.UseHttpsRedirection();
app.UseCors("AllowAll");
app.UseAuthorization();
app.MapControllers();

// Migración automática en desarrollo
if (app.Environment.IsDevelopment())
{
    using var scope = app.Services.CreateScope();
    var context = scope.ServiceProvider.GetRequiredService<TiendaContext>();
    await context.Database.MigrateAsync();
}

app.Run();
```

## Modelo y DTOs

```csharp
// Modelo
public class Producto
{
    public int Id { get; set; }
    public string Nombre { get; set; } = string.Empty;
    public decimal Precio { get; set; }
    public int Stock { get; set; }
    public int CategoriaId { get; set; }
}

// DTOs
public record ProductoDTO(string Nombre, decimal Precio, int Stock, int CategoriaId);
public record ProductoResponse(int Id, string Nombre, decimal Precio, int Stock);
public record ProductoActualizacion(string Nombre, decimal Precio, int Stock);
```

## Controller

```csharp
using Microsoft.AspNetCore.Mvc;
using Microsoft.EntityFrameworkCore;
using MiAPI.Data;
using MiAPI.Models;

[ApiController]
[Route("api/[controller]")]
public class ProductosController : ControllerBase
{
    private readonly TiendaContext _context;

    public ProductosController(TiendaContext context)
    {
        _context = context;
    }

    // GET: api/productos
    [HttpGet]
    [ProducesResponseType(typeof(List<ProductoResponse>), 200)]
    public async Task<ActionResult<List<ProductoResponse>>> ObtenerTodos()
    {
        var productos = await _context.Productos
            .Select(p => new ProductoResponse(p.Id, p.Nombre, p.Precio, p.Stock))
            .ToListAsync();
        
        return Ok(productos);
    }

    // GET: api/productos/5
    [HttpGet("{id}")]
    [ProducesResponseType(typeof(ProductoResponse), 200)]
    [ProducesResponseType(404)]
    public async Task<ActionResult<ProductoResponse>> ObtenerPorId(int id)
    {
        var producto = await _context.Productos.FindAsync(id);
        
        if (producto == null)
            return NotFound(new { mensaje = $"Producto {id} no encontrado" });
        
        return Ok(new ProductoResponse(producto.Id, producto.Nombre, producto.Precio, producto.Stock));
    }

    // POST: api/productos
    [HttpPost]
    [ProducesResponseType(typeof(ProductoResponse), 201)]
    [ProducesResponseType(400)]
    public async Task<ActionResult<ProductoResponse>> Crear(ProductoDTO dto)
    {
        if (dto.Precio <= 0)
            return BadRequest(new { mensaje = "El precio debe ser mayor a 0" });

        var producto = new Producto
        {
            Nombre = dto.Nombre,
            Precio = dto.Precio,
            Stock = dto.Stock,
            CategoriaId = dto.CategoriaId
        };

        _context.Productos.Add(producto);
        await _context.SaveChangesAsync();

        var respuesta = new ProductoResponse(producto.Id, producto.Nombre, producto.Precio, producto.Stock);
        return CreatedAtAction(
            nameof(ObtenerPorId),
            new { id = producto.Id },
            respuesta);
    }

    // PUT: api/productos/5
    [HttpPut("{id}")]
    [ProducesResponseType(204)]
    [ProducesResponseType(404)]
    public async Task<IActionResult> Actualizar(int id, ProductoActualizacion dto)
    {
        var producto = await _context.Productos.FindAsync(id);
        
        if (producto == null)
            return NotFound();

        producto.Nombre = dto.Nombre;
        producto.Precio = dto.Precio;
        producto.Stock = dto.Stock;

        await _context.SaveChangesAsync();
        return NoContent();
    }

    // DELETE: api/productos/5
    [HttpDelete("{id}")]
    [ProducesResponseType(204)]
    [ProducesResponseType(404)]
    public async Task<IActionResult> Eliminar(int id)
    {
        var producto = await _context.Productos.FindAsync(id);
        
        if (producto == null)
            return NotFound();

        _context.Productos.Remove(producto);
        await _context.SaveChangesAsync();
        return NoContent();
    }

    // GET: api/productos/buscar?termino=laptop
    [HttpGet("buscar")]
    public async Task<ActionResult<List<ProductoResponse>>> Buscar([FromQuery] string termino)
    {
        var productos = await _context.Productos
            .Where(p => p.Nombre.Contains(termino))
            .Select(p => new ProductoResponse(p.Id, p.Nombre, p.Precio, p.Stock))
            .ToListAsync();
        
        return Ok(productos);
    }
}
```

## Middleware personalizado

```csharp
// Logger personalizado
public class RequestLoggingMiddleware
{
    private readonly RequestDelegate _next;
    private readonly ILogger<RequestLoggingMiddleware> _logger;

    public RequestLoggingMiddleware(RequestDelegate next, ILogger<RequestLoggingMiddleware> logger)
    {
        _next = next;
        _logger = logger;
    }

    public async Task InvokeAsync(HttpContext context)
    {
        var stopwatch = Stopwatch.StartNew();
        
        _logger.LogInformation($"Request: {context.Request.Method} {context.Request.Path}");
        
        await _next(context);
        
        stopwatch.Stop();
        _logger.LogInformation(
            $"Response: {context.Response.StatusCode} en {stopwatch.ElapsedMilliseconds}ms");
    }
}

// Registrar middleware
app.UseMiddleware<RequestLoggingMiddleware>();
```

## Validación

```bash
dotnet add package FluentValidation.AspNetCore
```

```csharp
using FluentValidation;

public class ProductoDTOValidator : AbstractValidator<ProductoDTO>
{
    public ProductoDTOValidator()
    {
        RuleFor(x => x.Nombre)
            .NotEmpty().WithMessage("El nombre es requerido")
            .MaximumLength(100);

        RuleFor(x => x.Precio)
            .GreaterThan(0).WithMessage("El precio debe ser mayor a 0");

        RuleFor(x => x.Stock)
            .GreaterThanOrEqualTo(0).WithMessage("El stock no puede ser negativo");
    }
}

// Registrar en Program.cs
builder.Services.AddFluentValidationAutoValidation();
builder.Services.AddValidatorsFromAssemblyContaining<ProductoDTOValidator>();
```

## Autenticación JWT

```bash
dotnet add package Microsoft.AspNetCore.Authentication.JwtBearer
```

```csharp
// Configuración
builder.Services.AddAuthentication(JwtBearerDefaults.AuthenticationScheme)
    .AddJwtBearer(options =>
    {
        options.TokenValidationParameters = new TokenValidationParameters
        {
            ValidateIssuer = true,
            ValidateAudience = true,
            ValidateLifetime = true,
            ValidateIssuerSigningKey = true,
            ValidIssuer = builder.Configuration["Jwt:Issuer"],
            ValidAudience = builder.Configuration["Jwt:Audience"],
            IssuerSigningKey = new SymmetricSecurityKey(
                Encoding.UTF8.GetBytes(builder.Configuration["Jwt:Key"]!))
        };
    });

// Proteger endpoints
[ApiController]
[Route("api/[controller]")]
[Authorize]
public class AdminController : ControllerBase
{
    [HttpGet]
    public IActionResult ObtenerDatos()
    {
        return Ok(new { mensaje = "Datos secretos" });
    }
}

// Login endpoint
[HttpPost("login")]
public async Task<IActionResult> Login(LoginDTO dto)
{
    // Validar credenciales...
    var claims = new[]
    {
        new Claim(ClaimTypes.Name, dto.Username),
        new Claim(ClaimTypes.Role, "Admin")
    };

    var key = new SymmetricSecurityKey(Encoding.UTF8.GetBytes(_config["Jwt:Key"]!));
    var creds = new SigningCredentials(key, SecurityAlgorithms.HmacSha256);

    var token = new JwtSecurityToken(
        issuer: _config["Jwt:Issuer"],
        audience: _config["Jwt:Audience"],
        claims: claims,
        expires: DateTime.UtcNow.AddHours(1),
        signingCredentials: creds);

    return Ok(new { token = new JwtSecurityTokenHandler().WriteToken(token) });
}
```

## Ejercicio 11.1

Crea una API REST completa para una tienda con:
1. CRUD de productos con validación
2. Endpoints de búsqueda y filtrado
3. Autenticación JWT para operaciones de escritura
4. Documentación Swagger
5. Manejo de errores global

---

**Siguiente:** [Módulo 12: Testing y Buenas Prácticas](12-testing.md)

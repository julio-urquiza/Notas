# Módulo 12: Testing y Buenas Prácticas

## Tipos de Testing

| Tipo | Descripción | Herramienta |
|------|-------------|-------------|
| Unit Tests | Prueban unidades aisladas de código | xUnit, NUnit, MSTest |
| Integration Tests | Prueban componentes trabajando juntos | TestServer, WebApplicationFactory |
| E2E Tests | Prueban el sistema completo | Selenium, Playwright |

## xUnit

```bash
dotnet new xunit -n MiProyecto.Tests
dotnet add reference ../MiProyecto
```

### Estructura de test

```csharp
using Xunit;
using FluentAssertions;  // dotnet add package FluentAssertions

namespace MiProyecto.Tests;

public class CalculadoraTests
{
    private readonly Calculadora _calc;

    public CalculadoraTests()
    {
        _calc = new Calculadora();
    }

    [Fact]
    public void Sumar_DosNumeros_RetornaSuma()
    {
        // Arrange (preparar)
        int a = 5, b = 3;

        // Act (ejecutar)
        int resultado = _calc.Sumar(a, b);

        // Assert (verificar)
        resultado.Should().Be(8);
    }

    [Theory]
    [InlineData(2, 3, 5)]
    [InlineData(-1, 1, 0)]
    [InlineData(0, 0, 0)]
    public void Sumar_VariosCasos_RetornaResultadoCorrecto(int a, int b, int esperado)
    {
        _calc.Sumar(a, b).Should().Be(esperado);
    }

    [Fact]
    public void Dividir_PorCero_LanzaExcepcion()
    {
        Action accion = () => _calc.Dividir(10, 0);
        accion.Should().Throw<DivideByZeroException>();
    }
}
```

### Assert con FluentAssertions

```csharp
// Valores
resultado.Should().Be(42);
resultado.Should().NotBe(0);
resultado.Should().BeGreaterThan(10);
resultado.Should().BeInRange(1, 100);

// Strings
nombre.Should().NotBeNullOrEmpty();
nombre.Should().StartWith("A");
nombre.Should().Contain("test");

// Colecciones
lista.Should().HaveCount(3);
lista.Should().Contain(5);
lista.Should().BeInAscendingOrder();
lista.Should().OnlyContain(x => x > 0);

// Objetos
producto.Should().NotBeNull();
producto.Should().BeOfType<Producto>();
producto.Precio.Should().BePositive();

// Excepciones
accion.Should().Throw<InvalidOperationException>()
    .WithMessage("*inválido*");

// DateTime
fecha.Should().BeBefore(DateTime.Now);
fecha.Should().BeCloseTo(DateTime.Now, TimeSpan.FromSeconds(1));
```

### Tests con mocks (Moq)

```bash
dotnet add package Moq
```

```csharp
using Moq;

public class ProductoServiceTests
{
    private readonly Mock<IProductoRepository> _repoMock;
    private readonly ProductoService _service;

    public ProductoServiceTests()
    {
        _repoMock = new Mock<IProductoRepository>();
        _service = new ProductoService(_repoMock.Object);
    }

    [Fact]
    public async Task ObtenerProducto_Existe_RetornaProducto()
    {
        // Arrange
        var productoEsperado = new Producto { Id = 1, Nombre = "Laptop", Precio = 999 };
        _repoMock.Setup(r => r.GetByIdAsync(1))
            .ReturnsAsync(productoEsperado);

        // Act
        var resultado = await _service.ObtenerProductoAsync(1);

        // Assert
        resultado.Should().Be(productoEsperado);
        _repoMock.Verify(r => r.GetByIdAsync(1), Times.Once);
    }

    [Fact]
    public async Task CrearProducto_PrecioInvalido_LanzaExcepcion()
    {
        var dto = new ProductoDTO("Laptop", -100, 10, 1);
        
        await _service.Invoking(s => s.CrearProductoAsync(dto))
            .Should().ThrowAsync<ValidationException>()
            .WithMessage("*precio*");
    }
}
```

### Tests de integración

```csharp
using Microsoft.AspNetCore.Mvc.Testing;
using System.Net;
using System.Net.Http.Json;

public class ProductosIntegrationTests : IClassFixture<WebApplicationFactory<Program>>
{
    private readonly HttpClient _client;

    public ProductosIntegrationTests(WebApplicationFactory<Program> factory)
    {
        _client = factory.CreateClient();
    }

    [Fact]
    public async Task ObtenerProductos_RetornaOk()
    {
        var respuesta = await _client.GetAsync("/api/productos");
        
        respuesta.StatusCode.Should().Be(HttpStatusCode.OK);
        
        var productos = await respuesta.Content.ReadFromJsonAsync<List<ProductoResponse>>();
        productos.Should().NotBeEmpty();
    }

    [Fact]
    public async Task CrearProducto_RetornaCreated()
    {
        var dto = new ProductoDTO("Nuevo Producto", 99.99m, 10, 1);
        
        var respuesta = await _client.PostAsJsonAsync("/api/productos", dto);
        
        respuesta.StatusCode.Should().Be(HttpStatusCode.Created);
        respuesta.Headers.Location.Should().NotBeNull();
    }
}
```

## Ejecutar tests

```bash
# Ejecutar todos los tests
dotnet test

# Ejecutar tests específicos
dotnet test --filter "FullyQualifiedName~CalculadoraTests"

# Ejecutar con verbosidad
dotnet test --logger "console;verbosity=detailed"

# Cobertura de código
dotnet test /p:CollectCoverage=true
```

## Buenas Prácticas

### Nomenclatura

```csharp
// ✅ Correcto
public class PedidoService
{
    public async Task<Pedido> CrearPedidoAsync(CrearPedidoDTO dto) { }
    public async Task<Pedido?> ObtenerPedidoPorIdAsync(int id) { }
    public async Task<List<Pedido>> ObtenerPedidosPorClienteAsync(int clienteId) { }
    public async Task EliminarPedidoAsync(int id) { }
}

// ❌ Evitar
public class PedidoManager
{
    public Pedido Crear(CrearPedidoDTO dto) { }  // Ambiguo
    public Pedido? Get(int id) { }  // Genérico
    public void Delete(int id) { }  // Mezcla de inglés/español
}
```

### Inyección de dependencias

```csharp
// Registrar servicios en Program.cs
builder.Services.AddScoped<IProductoRepository, ProductoRepository>();
builder.Services.AddScoped<IProductoService, ProductoService>();

// Usar en controladores
[ApiController]
[Route("api/[controller]")]
public class ProductosController : ControllerBase
{
    private readonly IProductoService _service;

    public ProductosController(IProductoService service)
    {
        _service = service;
    }
}
```

### Manejo de errores global

```csharp
// Middleware de excepciones
public class ExceptionHandlerMiddleware
{
    private readonly RequestDelegate _next;
    private readonly ILogger<ExceptionHandlerMiddleware> _logger;

    public ExceptionHandlerMiddleware(RequestDelegate next, 
        ILogger<ExceptionHandlerMiddleware> logger)
    {
        _next = next;
        _logger = logger;
    }

    public async Task InvokeAsync(HttpContext context)
    {
        try
        {
            await _next(context);
        }
        catch (AppException ex)
        {
            _logger.LogWarning(ex, "Error de aplicación");
            context.Response.StatusCode = 400;
            await context.Response.WriteAsJsonAsync(new { error = ex.Message });
        }
        catch (Exception ex)
        {
            _logger.LogError(ex, "Error no controlado");
            context.Response.StatusCode = 500;
            await context.Response.WriteAsJsonAsync(new { error = "Error interno del servidor" });
        }
    }
}
```

### Configuración por ambiente

```json
// appsettings.json
{
  "ConnectionStrings": {
    "DefaultConnection": "Server=...;Database=TestDB;"
  }
}

// appsettings.Development.json
{
  "ConnectionStrings": {
    "DefaultConnection": "Server=(localdb)\\mssqllocaldb;Database=DevDB;"
  }
}

// appsettings.Production.json
{
  "ConnectionStrings": {
    "DefaultConnection": "Server=prod-server;Database=ProdDB;"
  }
}
```

## Proyecto Final

Crea una API completa de **Gestión de Tareas** con:

1. **Modelos**: Tarea, Proyecto, Usuario, Etiqueta
2. **Funcionalidades**:
   - CRUD completo
   - Filtros por estado, prioridad, fecha
   - Búsqueda por texto
   - Estadísticas por proyecto
3. **Seguridad**:
   - Autenticación JWT
   - Autorización por roles
4. **Calidad**:
   - Tests unitarios (80% cobertura)
   - Tests de integración
   - Validación con FluentValidation
   - Manejo de errores
5. **Documentación**:
   - Swagger/OpenAPI
   - README con instrucciones

### Estructura sugerida

```
GestionTareas/
├── GestionTareas.API/
│   ├── Controllers/
│   ├── DTOs/
│   ├── Models/
│   ├── Data/
│   ├── Services/
│   ├── Validators/
│   └── Program.cs
├── GestionTareas.Tests/
│   ├── Unit/
│   ├── Integration/
│   └── Helpers/
└── README.md
```

---

## ¡Felicitaciones!

Has completado el curso de C# y .NET. Ahora tienes las bases para:

- Desarrollar aplicaciones de consola
- Crear APIs REST con ASP.NET Core
- Trabajar con bases de datos usando Entity Framework
- Escribir código asíncrono y paralelo
- Implementar testing y buenas prácticas

### Próximos pasos

1. **Explorar más**: ASP.NET Core MVC, Blazor, MAUI
2. **Practicar**: Construye proyectos reales
3. **Comunidad**: Stack Overflow, GitHub, Microsoft Docs
4. **Certificaciones**: Microsoft Certified: Azure Developer Associate

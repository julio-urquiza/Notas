# Módulo 4: Programación Orientada a Objetos

## Clases y Objetos

```csharp
public class Persona
{
    // Campos (generalmente privados)
    private string _nombre;
    private int _edad;

    // Propiedades (forma estándar)
    public string Nombre
    {
        get => _nombre;
        set => _nombre = value ?? throw new ArgumentNullException(nameof(value));
    }

    public int Edad
    {
        get => _edad;
        set
        {
            if (value < 0)
                throw new ArgumentOutOfRangeException(nameof(value));
            _edad = value;
        }
    }

    // Propiedades automáticas (con campo implícito)
    public string Email { get; set; }
    public bool Activo { get; set; } = true;

    // Propiedades de solo lectura
    public DateTime FechaCreacion { get; } = DateTime.Now;

    // Propiedades calculadas
    public bool EsMayorDeEdad => Edad >= 18;

    // Constructores
    public Persona() : this("Sin nombre", 0) { }

    public Persona(string nombre, int edad)
    {
        Nombre = nombre;
        Edad = edad;
    }

    // Métodos
    public string Saludar()
    {
        return $"Hola, soy {Nombre} y tengo {Edad} años";
    }

    // Sobrecarga de métodos
    public string Saludar(string idioma)
    {
        return idioma.ToLower() switch
        {
            "es" => $"¡Hola! Soy {Nombre}",
            "en" => $"Hello! I'm {Nombre}",
            "fr" => $"Bonjour! Je suis {Nombre}",
            _ => Saludar()
        };
    }

    // Override
    public override string ToString()
    {
        return $"{Nombre} ({Edad} años)";
    }
}

// Uso
var persona = new Persona("Ana", 25);
Console.WriteLine(persona.Saludar());      // Hola, soy Ana y tengo 25 años
Console.WriteLine(persona.Saludar("en")); // Hello! I'm Ana
```

## Propiedades(init) - C# 9+

```csharp
public class Producto
{
    public int Id { get; init; }  // Solo se puede asignar al crear
    public string Nombre { get; init; } = string.Empty;
    public decimal Precio { get; set; }
}

var producto = new Producto { Id = 1, Nombre = "Laptop", Precio = 999.99m };
// producto.Id = 2;  // Error: No se puede modificar
```

## Herencia

```csharp
// Clase base
public class Animal
{
    public string Nombre { get; set; }
    public int Edad { get; set; }

    public virtual string HacerSonido()
    {
        return "...";
    }

    public override string ToString()
    {
        return $"{Nombre} ({Edad} años)";
    }
}

// Clase derivada
public class Perro : Animal
{
    public string Raza { get; set; }

    // Override del método virtual
    public override string HacerSonido()
    {
        return "Guau guau";
    }

    // Método nuevo
    public string Traer()
    {
        return $"{Nombre} trae la pelota";
    }
}

public class Gato : Animal
{
    public override string HacerSonido()
    {
        return "Miau";
    }
}

// Uso
Animal animal = new Perro { Nombre = "Rex", Edad = 3, Raza = "Pastor Alemán" };
Console.WriteLine(animal.HacerSonido());  // Guau guau (polimorfismo)

Perro perro = (Perro)animal;  // Cast explícito
Console.WriteLine(perro.Traer());

// Pattern matching con herencia
void DescribirAnimal(Animal a)
{
    switch (a)
    {
        case Perro p:
            Console.WriteLine($"Perro: {p.Nombre}, Raza: {p.Raza}");
            break;
        case Gato g:
            Console.WriteLine($"Gato: {g.Nombre}");
            break;
        default:
            Console.WriteLine($"Animal: {a.Nombre}");
            break;
    }
}
```

## Clases abstractas

```csharp
public abstract class Forma
{
    public string Color { get; set; }

    // Método abstracto (sin implementación)
    public abstract double CalcularArea();

    // Método concreto (con implementación)
    public string Describir()
    {
        return $"Soy una forma de color {Color} con área {CalcularArea():F2}";
    }
}

public class Circulo : Forma
{
    public double Radio { get; set; }

    public override double CalcularArea()
    {
        return Math.PI * Radio * Radio;
    }
}

public class Rectangulo : Forma
{
    public double Ancho { get; set; }
    public double Alto { get; set; }

    public override double CalcularArea()
    {
        return Ancho * Alto;
    }
}

// No se puede instanciar: var f = new Forma();  // Error
var circulo = new Circulo { Color = "Rojo", Radio = 5 };
Console.WriteLine(circulo.Describir()); // Soy una forma de color Rojo con área 78.54
```

## Interfaces

```csharp
public interface ICalculable
{
    double Calcular();
    string Descripcion { get; }
}

public interface IDeshabilitable
{
    bool Activo { get; set; }
    void Deshabilitar();
}

// Implementación múltiple
public class Descuento : ICalculable, IDeshabilitable
{
    public decimal Porcentaje { get; set; }
    public decimal MontoBase { get; set; }
    public bool Activo { get; set; } = true;

    public string Descripcion => $"Descuento del {Porcentaje}%";

    public double Calcular()
    {
        return (double)(MontoBase * (1 - Porcentaje / 100));
    }

    public void Deshabilitar()
    {
        Activo = false;
    }
}

// Interface con miembros estáticos (C# 11+)
public interface IMatematica
{
    static abstract double PI { get; }
    static abstract double Abs(double valor);
}

// Uso
ICalculable descuento = new Descuento { Porcentaje = 20, MontoBase = 100 };
Console.WriteLine($"{descuento.Descripcion}: {descuento.Calcular()}");
```

## Records (C# 9+)

```csharp
// Records son clases inmutables para datos
public record PersonaRecord(string Nombre, int Edad);

// Uso
var p1 = new PersonaRecord("Ana", 25);
var p2 = new PersonaRecord("Ana", 25);

Console.WriteLine(p1 == p2);  // true (igualdad por valor)

// Con propiedades adicionales
public record Direccion
{
    public string Calle { get; init; }
    public string Ciudad { get; init; }
}

// Record struct (value type)
public readonly record struct Punto(int X, int Y);
```

## Accesibilidad

```csharp
public class ClasePublica
{
    public int Publico { get; set; }          // Accesible desde cualquier lugar
    protected int Protegido { get; set; }     // Solo clases derivadas
    private int Privado { get; set; }         // Solo esta clase
    internal int Interno { get; set; }        // Solo dentro del ensamblado
    protected internal int ProtegidoInterno { get; set; }  // Derivadas + ensamblado
    private protected int PrivadoProtegido { get; set; }   // Solo derivadas en ensamblado
}
```

## Ejercicio 4.1

Crea una jerarquía de clases para un sistema de empleados:
1. Clase abstracta `Empleado` con nombre, salario y método abstracto `CalcularBonificacion()`
2. `EmpleadoTiempoCompleto` y `EmpleadoPorHoras` que hereden de `Empleado`
3. Una interfaz `IImprimible` con método `Imprimir()`
4. Implementa la interfaz en ambas clases

## Ejercicio 4.2

Convierte la jerarquía anterior para usar records donde sea apropiado (datos inmutables).

---

**Siguiente:** [Módulo 5: Colecciones y Genéricos](05-colecciones-genericos.md)

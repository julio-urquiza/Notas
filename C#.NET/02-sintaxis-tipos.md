# Módulo 2: Sintaxis y Tipos de Datos

## Variables y Constantes

```csharp
// Variables
int edad = 25;
string nombre = "Ana";
double salario = 3500.50;
bool activo = true;

// Constantes (solo lectura, valor en tiempo de compilación)
const double IVA = 0.21;
const string PAIS = "Argentina";

// Inferencia de tipos (var)
var edad2 = 30;          // int
var nombre2 = "Carlos";  // string
var lista = new List<int>(); // List<int>
```

## Tipos de Datos

### Tipos Value (se almacenan en la pila)

| Tipo | Tamaño | Rango |
|------|--------|-------|
| `byte` | 1 byte | 0 a 255 |
| `sbyte` | 1 byte | -128 a 127 |
| `short` | 2 bytes | -32,768 a 32,767 |
| `ushort` | 2 bytes | 0 a 65,535 |
| `int` | 4 bytes | -2.1B a 2.1B |
| `uint` | 4 bytes | 0 a 4.2B |
| `long` | 8 bytes | ±9.2 × 10¹⁸ |
| `ulong` | 8 bytes | 0 a 18.4 × 10¹⁸ |
| `float` | 4 bytes | Precisión 6-9 dígitos |
| `double` | 8 bytes | Precisión 15-17 dígitos |
| `decimal` | 16 bytes | Precisión 28-29 dígitos |
| `bool` | 1 bit | true / false |
| `char` | 2 bytes | Unicode (UTF-16) |

### Tipos Reference (se almacenan en el heap)

- `string`
- `object`
- `dynamic`
- Clases, arrays, interfaces

## Strings

```csharp
// Cadenas inmutables
string nombre = "Mundo";
string saludo = "Hola " + nombre;       // Concatenación
string saludo2 = $"Hola {nombre}!";    // String interpolation (recomendado)
string saludo3 = string.Format("Hola {0}!", nombre);

// Strings multilineales
string poema = @"
    Roses are red,
    Violets are blue,
    C# is awesome,
    And so are you.
";

// Métodos útiles
string texto = "  Hola Mundo  ";
texto.Length              // 14
texto.Trim()              // "Hola Mundo"
texto.ToUpper()           // "  HOLA MUNDO  "
texto.Contains("Mundo")   // true
texto.Replace("Mundo", "C#") // "  Hola C#  "
texto.Split(' ')          // ["", "", "Hola", "Mundo", "", ""]
texto.Substring(2, 4)     // "Hola"

// Verificación de null o vacío
string.IsNullOrEmpty(nombre)    // true si es null o ""
string.IsNullOrWhiteSpace(nombre) // true si es null, "" o "   "
```

## Operadores

```csharp
// Aritméticos: + - * / %
int resto = 10 % 3;  // 1

// Comparación: == != < > <= >=
bool esMayor = 5 > 3;  // true

// Lógicos: && || !
bool condicion = (edad > 18) && (edad < 65);

// Asignación compuesta: += -= *= /= %=
edad += 5;  // edad = edad + 5;

// Ternario
string resultado = (edad >= 18) ? "Mayor" : "Menor";

// Null coalescing
string? nombreNulo = null;
string nombreFinal = nombreNulo ?? "Anónimo";

// Null conditional
int? longitud = nombreNulo?.Length;  // null si nombreNulo es null
```

## Conversión de Tipos

```csharp
// Implícita (no pierde información)
int entero = 42;
double doble = entero;      // int -> double (OK)

// Explícita (puede perder información)
double pi = 3.14159;
int entero2 = (int)pi;      // 3 (trunca decimal)

// Métodos de conversión seguros
string numeroTexto = "123";
int numero = int.Parse(numeroTexto);           // Lanza excepción si falla
int numero2 = int.TryParse(numeroTexto, out int resultado) ? resultado : 0;

// Convert class (para conversiones entre tipos)
double valor = 45.67;
int entero3 = Convert.ToInt32(valor);  // 46 (redondea)
```

## Tuplas y ValueTypes

```csharp
// Tuplas (agrupar valores)
var persona = (Nombre: "Ana", Edad: 25, Email: "ana@email.com");
Console.WriteLine(persona.Nombre);  // "Ana"

// Descomposición
var (nombre, edad, email) = persona;
Console.WriteLine($"{nombre} tiene {edad} años");

// Deconstrucción con _ para ignorar
var (_,edadSolo,_) = persona;

// ValueTuple como retorno de método
(int min, int max) ObtenerRango(int[] numeros)
{
    return (numeros.Min(), numeros.Max());
}

var rango = ObtenerRango(new[] { 1, 5, 3, 9, 2 });
Console.WriteLine($"Min: {rango.min}, Max: {rango.max}");
```

## Enums

```csharp
enum DiaSemana
{
    Lunes,      // 0
    Martes,     // 1
    Miercoles,  // 2
    Jueves,     // 3
    Viernes,    // 4
    Sabado,     // 5
    Domingo     // 6
}

enum EstadoPedido : byte
{
    Pendiente = 1,
    Procesando = 2,
    Enviado = 3,
    Entregado = 4
}

DiaSemana hoy = DiaSemana.Miercoles;
Console.WriteLine((int)hoy);  // 2
```

## Ejercicio 2.1

Crea un programa que:
1. Declare variables de cada tipo básico
2. Las imprima con su tipo usando `GetType()`
3. Convierta un string a número y viceversa

```csharp
// Pista: usa la interpolación de strings
Console.WriteLine($"Tipo: {miVariable.GetType()}, Valor: {miVariable}");
```

## Ejercicio 2.2

Crea un enum `Color` y una tupla que represente un producto con nombre, precio y color. Imprime los datos del producto.

---

**Siguiente:** [Módulo 3: Estructuras de Control](03-estructuras-control.md)

# Módulo 2 — State (estado)

> 🎯 **Objetivo:** Manejar memoria interna del componente con `useState`, reaccionar a eventos y renderizar condicionales y listas correctamente.  
> ⏱️ **Tiempo estimado:** 60 min  
> 🔗 **Anterior:** [[Modulo 1 - Instalación y configuración]] | **Siguiente:** [[Modulo 3 - Props]]

---

## 🧠 1. ¿Qué es el estado (`state`)?

El **estado** es la **memoria interna del componente**. Guarda valores que cambian con el tiempo; cuando cambian, React **vuelve a renderizar** el componente mostrando el nuevo valor.

Para manejarlo usamos el hook `useState`:

```jsx
import { useState } from "react";

function Contador() {
  const [contador, setContador] = useState(0);

  return (
    <div>
      <p>Has hecho clic {contador} veces</p>
      <button onClick={() => setContador((prev) => prev + 1)}>Sumar</button>
    </div>
  );
}

export default Contador;
```

🔍 **Qué está pasando:**

- `useState(0)` devuelve un par: `[valorActual, funcionParaActualizarlo]`.
- `0` es el **valor inicial** (solo se usa en el primer render).
- Al llamar a `setContador`, React **programa un nuevo render** con el valor actualizado.

💡 `useState` puede guardar cualquier tipo: número, string, booleano, objeto o array.

### 🔄 Actualización con función actualizadora (recomendado)

Cuando el nuevo valor **depende del anterior**, pasá una función:

```jsx
setContador((prev) => prev + 1); // ✅ siempre usa el valor más reciente
// setContador(contador + 1);   // ⚠️ puede fallar si hay varias actualizaciones seguidas
```

Esto evita el problema de **estado obsoleto** cuando se encadenan llamadas en el mismo evento (por ejemplo, dos `setContador` juntos o un `setInterval`).

---

## 🖱️ 2. Eventos en React

React usa eventos parecidos a los del DOM, pero en **camelCase** y recibiendo una **función** (no un string):

```jsx
function Boton() {
  function handleClick() {
    alert("¡Hiciste clic!");
  }

  return <button onClick={handleClick}>Presióname</button>;
}
```

📌 Eventos más comunes:

| Evento | Cuándo se dispara |
|--------|-------------------|
| `onClick` | Clic en el elemento |
| `onChange` | Cambia el valor de un input |
| `onSubmit` | Se envía un formulario (recordá `e.preventDefault()`) |
| `onMouseEnter` / `onMouseLeave` | Entrar / salir con el cursor |
| `onKeyDown` | Presionar una tecla |

⚠️ `onClick={handleClick}` pasa la función; `onClick={handleClick()}` la ejecuta **en cada render** (error frecuente).

---

## 🎯 3. Renderizado condicional

React evalúa expresiones JS dentro de `{}`.

```jsx
function Usuario({ logueado }) {
  return <div>{logueado ? <h2>Bienvenido 🖐️</h2> : <h2>Iniciá sesión</h2>}</div>;
}
```

También podés usar `&&` para mostrar algo solo si se cumple la condición:

```jsx
{logueado && <p>Tenés mensajes nuevos</p>}
```

⚠️ **Cuidado con `0`:** `{count && <p>{count} mensajes</p>}` renderiza `0` en pantalla cuando `count === 0`. Usá `{count > 0 && ...}` o un ternario.

---

## 📋 4. Listas y la prop `key`

Usá `.map()` para transformar un array en elementos JSX:

```jsx
function ListaTareas() {
  const tareas = ["Estudiar React", "Hacer ejercicio", "Leer un libro"];

  return (
    <ul>
      {tareas.map((tarea) => (
        <li key={tarea}>{tarea}</li>
      ))}
    </ul>
  );
}
```

🔑 **La `key` le dice a React qué elemento es cuál** entre renders para reutilizar el DOM correctamente:

- ✅ Usá un **ID estable y único**: `key={tarea.id}`.
- ⚠️ Evitá `key={index}` si la lista se reordena, se filtra o se insertan elementos al principio: puede generar bugs de estado y renders incorrectos.
- ❌ No uses `Math.random()` ni valores que cambian en cada render.

```jsx
const [tareas, setTareas] = useState([
  { id: 1, texto: "Estudiar React", completada: false },
  { id: 2, texto: "Hacer ejercicio", completada: true },
]);

<ul>
  {tareas.map((tarea) => (
    <li key={tarea.id}>{tarea.texto}</li>
  ))}
</ul>
```

---

## 🧩 5. Ejemplo completo: Contador con control

```jsx
import { useState } from "react";

export default function Contador() {
  const [contador, setContador] = useState(0);

  const incrementar = () => setContador((prev) => prev + 1);
  const decrementar = () => setContador((prev) => prev - 1);
  const reiniciar = () => setContador(0);

  return (
    <div>
      <h2>Contador: {contador}</h2>
      <button onClick={decrementar}>-</button>
      <button onClick={incrementar}>+</button>
      <button onClick={reiniciar}>Reiniciar</button>
      {contador === 10 && <p>¡Llegaste a 10! 🎉</p>}
    </div>
  );
}
```

✅ **Lo que aprendés acá:** `useState`, eventos `onClick`, renderizado condicional y re-render automático.

---

## 🛒 6. Ejemplo completo: Lista de Compras

```jsx
import { useState } from "react";

export default function ListaCompras() {
  const [producto, setProducto] = useState("");
  const [lista, setLista] = useState([]);

  function agregarProducto(e) {
    e.preventDefault();
    const texto = producto.trim();
    if (!texto) return;

    // ✅ siempre creamos un array nuevo, nunca mutamos el estado
    setLista((prev) => [...prev, { id: crypto.randomUUID(), texto }]);
    setProducto("");
  }

  function eliminarProducto(id) {
    setLista((prev) => prev.filter((item) => item.id !== id));
  }

  return (
    <div style={{ textAlign: "center", marginTop: "20px" }}>
      <h2>🛒 Lista de Compras</h2>
      <form onSubmit={agregarProducto}>
        <input
          type="text"
          placeholder="Agregar producto..."
          value={producto}
          onChange={(e) => setProducto(e.target.value)}
        />
        <button type="submit" style={{ marginLeft: "10px" }}>
          Agregar
        </button>
      </form>

      {lista.length === 0 ? (
        <p>No hay productos en la lista 😅</p>
      ) : (
        <ul>
          {lista.map((item) => (
            <li key={item.id}>
              {item.texto}{" "}
              <button onClick={() => eliminarProducto(item.id)} aria-label={`Eliminar ${item.texto}`}>
                ❌
              </button>
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}
```

📌 **Inmutabilidad:** nunca hagas `lista.push(...)` ni `lista[0].texto = ...`. React detecta cambios por **referencia**; siempre creá un array/objeto nuevo (`[...prev]`, `{...prev}`).

---

## ✅ Resumen

| Concepto | Qué hace | Ejemplo |
|----------|----------|---------|
| `useState` | Guarda estado local del componente | `const [n, setN] = useState(0)` |
| Actualizador funcional | Evita estado obsoleto | `setN(prev => prev + 1)` |
| `onChange` | Sincroniza un input con el estado | `value={x} onChange={e => setX(e.target.value)}` |
| Condicional | Muestra UI según una condición | `{ok && <p>...</p>}` |
| `key` | Identifica elementos de una lista | `key={item.id}` |

---

## ⚠️ Errores comunes

- **Mutar el estado**: `lista.push("pan"); setLista(lista);` → no dispara render. Usá `setLista([...lista, "pan"])`.
- **Llamar al setter durante el render**: `setContador(1)` directo en el cuerpo del componente → bucle infinito.
- **Usar `key={index}`** en listas dinámicas → estados mezclados al reordenar.
- **Olvidar `value` en el input** → pasa a ser no controlado y se desincroniza del estado.

---

## 🧪 Ejercicios

1. Modificá el contador para que sume de **2 en 2** y no permita bajar de 0.
2. Agregá al `ListaCompras` un botón **「Vaciar lista」** y un contador de productos.
3. Creá un componente `Interruptor` (switch on/off) usando `useState(false)` y renderizado condicional.

<details>
<summary>💡 Solución orientativa (ejercicio 1)</summary>

```jsx
const incrementar = () => setContador((prev) => prev + 2);
const decrementar = () => setContador((prev) => Math.max(0, prev - 2));
```

</details>

<details>
<summary>💡 Solución orientativa (ejercicio 3)</summary>

```jsx
import { useState } from "react";

export default function Interruptor() {
  const [activo, setActivo] = useState(false);

  return (
    <button onClick={() => setActivo((prev) => !prev)}>
      {activo ? "🔔 Notificaciones activadas" : "🔕 Notificaciones desactivadas"}
    </button>
  );
}
```

</details>

---

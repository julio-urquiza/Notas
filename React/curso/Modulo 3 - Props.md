# Módulo 3 — Props

> 🎯 **Objetivo:** Pasar datos y funciones entre componentes, entender el flujo unidireccional y aplicar composición para evitar prop drilling.  
> ⏱️ **Tiempo estimado:** 50 min  
> 🔗 **Anterior:** [[Modulo 2 - State]] | **Siguiente:** [[Modulo 4 - Ciclo de vida y useEffect]]

---

## 🧩 1. Qué son las props

**Props** (abreviatura de _properties_) son **datos que se envían desde un componente padre a uno hijo**. Te permiten **reutilizar componentes** y hacerlos dinámicos.

📘 Las props son **solo de lectura** (inmutables): el hijo **nunca** las modifica directamente.

```jsx
function Saludo({ nombre }) {
  return <h2>Hola, {nombre} 👋</h2>;
}

export default function App() {
  return (
    <div>
      <Saludo nombre="Julio" />
      <Saludo nombre="María" />
    </div>
  );
}
```

🔍 Qué pasa:

- `App` envía la prop `nombre` a `Saludo`.
- `Saludo` la recibe por desestructuración y la usa en su JSX.

### Valores por defecto y spread

```jsx
function Saludo({ nombre = "invitado", entusiasmo = "👋" }) {
  return <h2>Hola, {nombre} {entusiasmo}</h2>;
}

const datos = { nombre: "Julio", entusiasmo: "🎉" };
<Saludo {...datos} />; // equivalente a <Saludo nombre="Julio" entusiasmo="🎉" />
```

### La prop especial `children`

Permite **componer** componentes envolviendo contenido:

```jsx
function Tarjeta({ titulo, children }) {
  return (
    <section>
      <h3>{titulo}</h3>
      {children}
    </section>
  );
}

<Tarjeta titulo="Resumen">
  <p>Este texto llega como <code>children</code>.</p>
</Tarjeta>
```

---

## ⚙️ 2. Enviar funciones como props (hijo → padre)

También podés pasar **funciones**. Así el hijo **notifica** al padre cuando ocurre algo, sin conocer la lógica del padre.

```jsx
function Boton({ onSaludar }) {
  return <button onClick={onSaludar}>Saludar</button>;
}

export default function App() {
  function mostrarSaludo() {
    alert("¡Hola desde el padre!");
  }

  return <Boton onSaludar={mostrarSaludo} />;
}
```

📘 Explicación:

- El **padre** define la función y se la pasa como prop (`onSaludar`).
- El **hijo** la ejecuta cuando el usuario hace clic.

🔔 Por convención, las props que son callbacks empiezan con `on` (`onClick`, `onSubmit`, `onCambio`, `onEliminar`).

---

## 🔁 3. Flujo de datos unidireccional

```text
Padre → Hijo → Nieto
```

- El **estado vive en un componente** (el padre, o el más cercano a todos los que lo necesitan: *state lifting*).
- Los datos **bajan** por props.
- Si un hijo necesita **modificar** algo del padre, lo hace llamando a una **función que el padre le pasó**.

```
App (tiene el estado)
 ├── baja: items         ──▶ Lista
 └── sube: onAgregarItem ◀──  Formulario
```

---

## 🧱 4. Composición vs. prop drilling

El **prop drilling** ocurre cuando tenés que pasar una prop por muchos niveles (`App → A → B → C`) solo para que un componente lejano la use.

Antes de recurrir a estado global, probá **composición**: pasar el JSX ya armado como `children` evita atraviesar capas intermedias.

```jsx
// ❌ prop drilling: Layout no usa el usuario, solo lo reenvía
function Layout({ usuario }) {
  return <Menu usuario={usuario} />;
}

// ✅ composición: App decide qué mostrar dentro del Layout
function Layout({ children }) {
  return <div className="layout">{children}</div>;
}

<Layout>
  <Menu usuario={usuario} />
</Layout>
```

Cuando la composición no alcanza (datos muy compartidos o muy lejanos), usá **Context API** ([[Modulo 6 - Context API y Estado Global]]) o un gestor de estado como **Zustand**.

---

## 🎯 5. Ejemplo práctico — Lista dinámica con input

Vamos a armar dos componentes: `App` (padre, dueño del estado) y `Lista` (hijo, solo presenta).

### 🔹 `src/App.jsx`

```jsx
import { useState } from "react";
import Lista from "./components/Lista";

export default function App() {
  const [items, setItems] = useState([]);
  const [nuevoItem, setNuevoItem] = useState("");

  function agregarItem(e) {
    e.preventDefault();
    const texto = nuevoItem.trim();
    if (!texto) return;

    setItems((prev) => [...prev, { id: crypto.randomUUID(), texto }]);
    setNuevoItem("");
  }

  function eliminarItem(id) {
    setItems((prev) => prev.filter((item) => item.id !== id));
  }

  return (
    <div>
      <h2>📦 Lista dinámica</h2>
      <form onSubmit={agregarItem}>
        <input
          type="text"
          placeholder="Nuevo ítem..."
          value={nuevoItem}
          onChange={(e) => setNuevoItem(e.target.value)}
        />
        <button type="submit">Agregar</button>
      </form>

      {/* Datos hacia abajo + callback hacia arriba */}
      <Lista elementos={items} onEliminar={eliminarItem} />
    </div>
  );
}
```

### 🔹 `src/components/Lista.jsx`

```jsx
export default function Lista({ elementos, onEliminar }) {
  if (elementos.length === 0) {
    return <p>No hay elementos 😅</p>;
  }

  return (
    <ul>
      {elementos.map((el) => (
        <li key={el.id}>
          {el.texto}
          <button onClick={() => onEliminar(el.id)} aria-label={`Eliminar ${el.texto}`}>
            ❌
          </button>
        </li>
      ))}
    </ul>
  );
}
```

📘 **Qué aprendés con este ejercicio:**

- El estado (`items`) vive en el padre.
- El hijo `Lista` **recibe datos** por props y **notifica** acciones mediante `onEliminar`.
- Cuando cambia el estado del padre, React vuelve a renderizar ambos componentes automáticamente.

---

## ✅ Resumen

| Concepto | Qué hace | Ejemplo |
|----------|----------|---------|
| Props | Datos de padre a hijo (solo lectura) | `<Saludo nombre="Julio" />` |
| Callback prop | Notificación de hijo a padre | `<Boton onSaludar={fn} />` |
| `children` | Contenido envuelto por el componente | `<Tarjeta>...</Tarjeta>` |
| *State lifting* | Subir el estado al ancestor común | Estado en `App`, no en `Lista` |
| Composición | Alternativa simple al prop drilling | `<Layout>{contenido}</Layout>` |

---

## ⚠️ Errores comunes

- Intentar modificar una prop dentro del hijo (`nombre = "Otro"`): las props son de solo lectura.
- Pasar `onClick={onSaludar()}` en vez de `onClick={onSaludar}`.
- Duplicar una prop del DOM en el componente sin reenviarla (por ejemplo, olvidar `className` en un `Boton` reutilizable).
- Usar `key={index}` en la lista del ejemplo: al eliminar un elemento se mezclan las keys.

---

## 🧪 Ejercicios

1. Creá un componente `Boton` reutilizable que reciba `children`, `variant` (`"primario"` | `"secundario"`) y `onClick`, y reenvíe el resto de props con `{...props}`.
2. Armá un `ContadorPadre` que muestre el valor y pase `valor` y `onIncrementar` a un hijo `ContadorDisplay`.
3. Refactorizá un caso de prop drilling de 3 niveles usando `children`.

<details>
<summary>💡 Solución orientativa (ejercicio 1)</summary>

```jsx
export default function Boton({ children, variant = "primario", ...props }) {
  return (
    <button className={`btn btn-${variant}`} {...props}>
      {children}
    </button>
  );
}

// Uso:
<Boton variant="secundario" onClick={() => alert("Listo")} disabled={false}>
  Guardar
</Boton>
```

</details>

---

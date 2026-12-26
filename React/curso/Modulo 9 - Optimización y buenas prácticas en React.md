# Módulo 9 — Optimización y buenas prácticas

> 🎯 **Objetivo:** Mejorar el rendimiento de apps React con `memo`, `useMemo`, `useCallback`, carga diferida y medición con React DevTools, sin caer en optimización prematura.  
> ⏱️ **Tiempo estimado:** 60 min  
> 🔗 **Anterior:** [[Modulo 8 - Formularios y Validaciones en React]] | **Siguiente:** [[Modulo 10 - Proyecto final de React]]

---

## 🚦 0. Antes de optimizar: medí

React ya es rápido por defecto. **No memorices todo**: cada `memo`/`useMemo`/`useCallback` agrega complejidad y memoria.

1. Usá la pestaña **Profiler** de *React Developer Tools* y grabá una interacción.
2. Identificá el componente que realmente tarda o se re-renderiza de más.
3. Aplicá la herramienta mínima que resuelva ese caso y **volvé a medir**.

---

## 🔹 1. `memo()` (antes `React.memo`)

Evita re-renderizar un componente si sus props son **iguales por referencia** (comparación superficial).

```jsx
import { memo } from "react";

const Usuario = memo(function Usuario({ nombre }) {
  console.log("Renderizando usuario...");
  return <p>{nombre}</p>;
});

export default Usuario;
```

✅ Ideal para: componentes puros que reciben props primitivas y aparecen en listas grandes, tablas o tarjetas costosas.

⚠️ Si pasás un **objeto o función nueva en cada render**, `memo` no sirve de nada (por eso se combina con `useMemo` / `useCallback`).

---

## 🔹 2. `useMemo()`

Memoriza el **resultado de un cálculo** mientras no cambien sus dependencias.

```jsx
import { useMemo } from "react";

const usuariosActivos = useMemo(() => {
  return listaUsuarios.filter((u) => u.activo).sort((a, b) => a.nombre.localeCompare(b.nombre));
}, [listaUsuarios]);
```

✅ React solo recalcula si `listaUsuarios` cambia.  
✅ Ideal para: filtros, ordenamientos, agregaciones o cálculos pesados.

❌ No lo uses para cálculos triviales (`a + b`) ni como mecanismo de corrección de bugs.

---

## 🔹 3. `useCallback()`

Memoriza **la referencia de una función** mientras no cambien sus dependencias.

```jsx
import { useCallback, useState } from "react";
import { memo } from "react";

const Fila = memo(function Fila({ producto, onAgregar }) {
  return <button onClick={() => onAgregar(producto.id)}>Agregar {producto.nombre}</button>;
});

export default function ListaProductos({ productos }) {
  const [carrito, setCarrito] = useState([]);

  // ✅ estable entre renders → no invalida el memo de Fila
  const agregar = useCallback((id) => {
    setCarrito((prev) => [...prev, id]);
  }, []); // no depende de ninguna variable del render

  return (
    <ul>
      {productos.map((p) => (
        <li key={p.id}>
          <Fila producto={p} onAgregar={agregar} />
        </li>
      ))}
    </ul>
  );
}
```

✅ Ideal para: callbacks pasados a hijos memoizados o usados como dependencia de un `useEffect`.

💡 Si la función usa estado, incluí la dependencia o usá la **función actualizadora**:

```jsx
const duplicar = useCallback(() => setCount((prev) => prev * 2), []);
// ✅ sin depender de `count`, la referencia sigue siendo estable
```

---

## 🔹 4. `lazy()` + `Suspense` (code splitting)

Cargá componentes **solo cuando se necesitan** para reducir el bundle inicial:

```jsx
import { lazy, Suspense, useState } from "react";

const PaginaPerfil = lazy(() => import("./pages/PaginaPerfil"));

export default function App() {
  const [mostrar, setMostrar] = useState(false);

  return (
    <div>
      <button onClick={() => setMostrar(true)}>Abrir perfil</button>
      {mostrar && (
        <Suspense fallback={<p>Cargando perfil...</p>}>
          <PaginaPerfil />
        </Suspense>
      )}
    </div>
  );
}
```

✅ Vite separa automáticamente `PaginaPerfil` en un chunk aparte.  
✅ Con React Router, combiná `lazy` con `<Suspense>` a nivel de ruta.

`<Suspense fallback={...}>` muestra una UI temporal mientras el componente diferido se descarga.

---

## 🔹 5. Listas grandes: virtualización

Si renderizás **miles de filas**, `memo` no alcanza: el cuello de botella es la cantidad de nodos del DOM. Usá **virtualización** (renderizar solo lo visible):

```bash
npm install @tanstack/react-virtual
```

> Librerías habituales: `@tanstack/react-virtual`, `react-window`.

---

## 🔹 6. React 18/19: `useTransition` y `useDeferredValue`

Para mantener la UI respondiente durante filtros o búsquedas pesadas:

```jsx
import { useState, useDeferredValue, useMemo } from "react";

export default function Buscador({ items }) {
  const [query, setQuery] = useState("");
  const deferredQuery = useDeferredValue(query); // se actualiza en un render de baja prioridad

  const resultados = useMemo(
    () => items.filter((i) => i.nombre.toLowerCase().includes(deferredQuery.toLowerCase())),
    [items, deferredQuery]
  );

  return (
    <>
      <input value={query} onChange={(e) => setQuery(e.target.value)} />
      <p>{resultados.length} resultados</p>
      {/* El input responde al instante; la lista se actualiza sin bloquearlo */}
    </>
  );
}
```

Ver más en [[Modulo 11 - Hooks avanzados y React moderno]].

---

## 🗂️ 7. Estructura profesional de proyectos

```text
src/
 ├─ components/       # UI reutilizable (Button/, Navbar/, ...)
 │   ├─ Button/
 │   │   ├─ Button.jsx
 │   │   └─ Button.css
 │   └─ Navbar/
 ├─ pages/            # Vistas asociadas a rutas
 │   ├─ Home.jsx
 │   └─ About.jsx
 ├─ hooks/            # Custom hooks
 │   └─ useAuth.js
 ├─ context/          # Providers globales
 │   └─ AuthContext.jsx
 ├─ services/         # Llamadas a APIs / adaptadores
 │   └─ api.js
 ├─ utils/            # Funciones puras
 ├─ assets/           # Imágenes, fuentes
 ├─ App.jsx
 └─ main.jsx
```

📦 **Ventajas:** separá lógica, UI y páginas; escala mejor en equipos y facilita testing y refactors.

---

## ✅ Resumen

| Concepto | Qué hace | Cuándo usar |
|----------|----------|-------------|
| `memo` | Evita re-render de componente | Props estables + render costoso |
| `useMemo` | Memoriza un valor calculado | Cálculos pesados |
| `useCallback` | Memoriza una función | Callbacks hacia hijos `memo` |
| `lazy` + `Suspense` | Carga diferida de código | Rutas y componentes pesados |
| Virtualización | Renderiza solo lo visible | Listas de miles de items |
| `useDeferredValue` | Prioriza la respuesta del input | Búsquedas/filtros en vivo |
| Perfilado | Mide antes y después | Siempre que optimices |

---

## ⚠️ Errores comunes

- Usar `React.memo(...)` sin importar `React` (con Vite hace falta `import { memo } from "react"` o `import React`).
- Envolver todo con `memo`/`useCallback` «por si acaso» → más código, sin ganancia medible.
- `useMemo(() => <Componente />, [])` → JSX no necesita memorizarse así; para eso existe `memo`.
- Pasar `{...props}` o `style={{ color: "red" }}` inline a un hijo `memo`: cada render crea un objeto nuevo y rompe la memoización.

---

## 🧪 Ejercicios

1. Creá una lista de 500 números con un botón que incrementa un contador del padre. Verificá en el **Profiler** cuántos hijos se re-renderizan y optimizalo con `memo`.
2. Agregá un filtro costoso (por ejemplo, `Array.from({ length: 20000 }, ...)`) y memorizalo con `useMemo`.
3. Dividí una vista pesada en un componente cargado con `lazy` + `Suspense`.

<details>
<summary>💡 Solución orientativa (ejercicio 1)</summary>

```jsx
import { memo, useState } from "react";

const Fila = memo(function Fila({ numero }) {
  return <li>{numero}</li>;
});

export default function App() {
  const [contador, setContador] = useState(0);
  const filas = Array.from({ length: 500 }, (_, i) => i + 1);

  return (
    <>
      <button onClick={() => setContador((p) => p + 1)}>Contador: {contador}</button>
      <ul>{filas.map((n) => <Fila key={n} numero={n} />)}</ul>
    </>
  );
}
```

> Nota: `filas` se recalcula en cada render, pero los números son primitivos y `Fila` es `memo`, así que ninguna fila se vuelve a renderizar al cambiar `contador`.

</details>

---

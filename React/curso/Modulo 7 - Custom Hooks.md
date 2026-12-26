# Módulo 7 — Custom Hooks

> 🎯 **Objetivo:** Crear tus propios hooks para reutilizar lógica de estado y efectos entre componentes, respetando las reglas de los hooks.  
> ⏱️ **Tiempo estimado:** 60 min  
> 🔗 **Anterior:** [[Modulo 6 - Context API y Estado Global]] | **Siguiente:** [[Modulo 8 - Formularios y Validaciones en React]]

---

## 🧠 1. ¿Qué es un Custom Hook?

Un **Custom Hook** es una **función de JavaScript** que:

- Empieza con la palabra **`use`** (convención obligatoria para que ESLint valide las reglas de hooks).
- Puede usar otros hooks (`useState`, `useEffect`, `useMemo`, `useContext`, ...).
- Devuelve valores, funciones o ambos para usar en tus componentes.

🟢 Sirve para **extraer lógica repetida** y separar **lógica** de **presentación**.

> ⚠️ **Reglas de los hooks** (se aplican también a los custom hooks):
> 1. Llamalos **solo en el nivel superior** de un componente funcional o de otro hook (nunca dentro de `if`, `for` ni callbacks).
> 2. Llamalos **solo desde componentes de React o custom hooks** (no en funciones normales).

---

## 🧩 2. Ejemplo clásico: `useLocalStorage`

Queremos guardar y recuperar datos del `localStorage` de forma **automática y reutilizable**.

📄 `src/hooks/useLocalStorage.js`

```js
import { useState, useEffect } from "react";

export function useLocalStorage(key, initialValue) {
  const [value, setValue] = useState(() => {
    try {
      const stored = window.localStorage.getItem(key);
      return stored !== null ? JSON.parse(stored) : initialValue;
    } catch {
      // Si el JSON está corrupto o localStorage no está disponible
      return initialValue;
    }
  });

  useEffect(() => {
    try {
      window.localStorage.setItem(key, JSON.stringify(value));
    } catch (err) {
      console.warn("No se pudo guardar en localStorage:", err);
    }
  }, [key, value]);

  return [value, setValue]; // misma interfaz que useState ✅
}
```

👉 Explicación:

- Usa **inicialización perezosa** (`useState(() => ...)`): lee `localStorage` **una sola vez**, no en cada render.
- Maneja errores de `JSON.parse` o cuotas excedidas.
- Devuelve `[value, setValue]`, así se usa igual que `useState`.

### Cómo usarlo

```jsx
import { useLocalStorage } from "./hooks/useLocalStorage";

export default function App() {
  const [nombre, setNombre] = useLocalStorage("nombreUsuario", "");

  return (
    <div>
      <input
        value={nombre}
        onChange={(e) => setNombre(e.target.value)}
        placeholder="Tu nombre..."
      />
      <p>Hola, {nombre || "invitado"} 👋</p>
    </div>
  );
}
```

✅ Si recargás la página, el valor sigue ahí.

---

## 🌐 3. Otro ejemplo: `useFetch` con cancelación

📄 `src/hooks/useFetch.js`

```js
import { useState, useEffect, useCallback } from "react";

export function useFetch(url) {
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(Boolean(url));
  const [error, setError] = useState(null);

  const refetch = useCallback(() => {
    setLoading(true);
    setError(null);
  }, []);

  useEffect(() => {
    if (!url) {
      setData(null);
      setLoading(false);
      return;
    }

    const controller = new AbortController();

    async function cargar() {
      try {
        setLoading(true);
        setError(null);
        const res = await fetch(url, { signal: controller.signal });
        if (!res.ok) throw new Error(`Error HTTP ${res.status}`);
        setData(await res.json());
      } catch (err) {
        if (err.name !== "AbortError") setError(err.message);
      } finally {
        if (!controller.signal.aborted) setLoading(false);
      }
    }

    cargar();
    return () => controller.abort(); // cancela si cambia la URL o se desmonta
  }, [url, refetch]);

  return { data, loading, error, refetch };
}
```

🧩 Uso:

```jsx
import { useFetch } from "./hooks/useFetch";

export default function Users() {
  const { data, loading, error } = useFetch(
    "https://jsonplaceholder.typicode.com/users"
  );

  if (loading) return <p>Cargando...</p>;
  if (error) return <p role="alert">Error: {error}</p>;

  return (
    <ul>
      {data.map((user) => (
        <li key={user.id}>{user.name}</li>
      ))}
    </ul>
  );
}
```

> 📌 Este `useFetch` es para **aprender** el patrón. En proyectos reales usá **[TanStack Query](https://tanstack.com/query/latest)** (`useQuery`): tiene caché, reintentos, deduplicación, refetch en foco y muchísimo más.

---

## 💡 4. Cuándo conviene crear un Custom Hook

✅ Cuando tenés **lógica repetida** entre varios componentes.  
✅ Cuando querés **separar lógica de presentación** (el componente solo renderiza).  
✅ Cuando encapsulás **efectos externos** (fetch, localStorage, eventos del navegador, suscripciones).

❌ No conviene si solo lo usás **una vez** o si no aporta claridad: un wrapper innecesario solo agrega indirección.

| Hook | Qué hace | Reutilizable |
|------|----------|--------------|
| `useState` | Estado interno del componente | Se usa **dentro** de custom hooks |
| `useEffect` | Efectos secundarios | Se usa **dentro** de custom hooks |
| `useLocalStorage` | Persistir estado en `localStorage` | ✅ Sí, en cualquier componente |
| `useFetch` | Obtener datos de una API | ✅ Sí (o reemplazar por TanStack Query) |

---

## 🧠 5. Ejercicios

1. Creá `useWindowWidth()` que devuelva el ancho actual de la ventana y se actualice al redimensionar (con cleanup).
2. Creá `useToggle(initial = false)` que devuelva `[valor, toggle, setValor]`.
3. Mejorá `useFetch` para que acepte `options` (headers, método) y exponga una función `refetch()` real.

<details>
<summary>💡 Solución orientativa (ejercicio 1)</summary>

```js
import { useState, useEffect } from "react";

export function useWindowWidth() {
  const [width, setWidth] = useState(() => window.innerWidth);

  useEffect(() => {
    const handleResize = () => setWidth(window.innerWidth);
    window.addEventListener("resize", handleResize);
    return () => window.removeEventListener("resize", handleResize);
  }, []);

  return width;
}
```

</details>

<details>
<summary>💡 Solución orientativa (ejercicio 2)</summary>

```js
import { useState, useCallback } from "react";

export function useToggle(initial = false) {
  const [valor, setValor] = useState(initial);
  const toggle = useCallback(() => setValor((prev) => !prev), []);
  return [valor, toggle, setValor];
}
```

</details>

---

## ✅ Resumen

| Concepto | Regla clave |
|----------|-------------|
| Nombre | Siempre empieza con `use` |
| Llamadas | Solo en nivel superior de componentes o hooks |
| Composición | Puede combinar varios hooks de React |
| Contrato | Devuelve lo que el componente necesita (array u objeto) |
| Limpieza | Todo listener/timer/petición debe tener cleanup |

---

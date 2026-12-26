# Módulo 11 — Hooks avanzados y React moderno

> 🎯 **Objetivo:** Completar el toolkit con `useReducer`, `useRef`, `useId`, `useTransition`, acciones de React 19 y manejo de datos del servidor con TanStack Query.  
> ⏱️ **Tiempo estimado:** 75 min  
> 🔗 **Anterior:** [[Modulo 10 - Proyecto final de React]] | **Siguiente:** [[Modulo 12 - Testing y despliegue]]

---

## 🔁 1. `useReducer`: estado con lógica centralizada

Cuando un componente tiene **muchas transiciones de estado** o el siguiente estado depende de una acción concreta, `useReducer` ordena mejor que varios `useState`.

```jsx
import { useReducer } from "react";

const estadoInicial = { count: 0 };

function reducer(state, action) {
  switch (action.type) {
    case "incrementar": return { ...state, count: state.count + (action.paso ?? 1) };
    case "decrementar": return { ...state, count: state.count - 1 };
    case "reiniciar":   return estadoInicial;
    default:            throw new Error(`Acción desconocida: ${action.type}`);
  }
}

export default function ContadorReducer() {
  const [state, dispatch] = useReducer(reducer, estadoInicial);

  return (
    <div>
      <p>Contador: {state.count}</p>
      <button onClick={() => dispatch({ type: "decrementar" })}>-</button>
      <button onClick={() => dispatch({ type: "incrementar", paso: 2 })}>+2</button>
      <button onClick={() => dispatch({ type: "reiniciar" })}>Reiniciar</button>
    </div>
  );
}
```

| Cuándo usar | `useState` | `useReducer` |
|-------------|-----------|--------------|
| Valor simple / independiente | ✅ | ❌ |
| Varios campos que cambian juntos | ✅ | ⚪ |
| Lógica de transición compleja o acciones nombradas | ❌ | ✅ |

💡 El `reducer` debe ser **puro** (sin fetch, sin `Date.now()`, sin mutar argumentos).

---

## 📌 2. `useRef`: valor mutable sin re-render y acceso al DOM

`useRef(initial)` devuelve `{ current: initial }`. Cambiar `ref.current` **no dispara re-render**.

### a) Enfocar un input

```jsx
import { useRef } from "react";

export default function Buscador() {
  const inputRef = useRef(null);

  return (
    <div>
      <input ref={inputRef} placeholder="Buscar..." />
      <button onClick={() => inputRef.current?.focus()}>Enfocar</button>
    </div>
  );
}
```

### b) Guardar un valor entre renders (sin mostrarlo)

```jsx
const renders = useRef(0);
renders.current += 1; // no provoca re-render
```

⚠️ **No leas ni escribas `ref.current` durante el render** (solo en handlers o efectos).

> 🆕 En React 19, `ref` puede pasarse como **prop normal** a componentes funcionales (ya no hace falta `forwardRef` en la mayoría de los casos).

---

## 🆔 3. `useId`: IDs únicos y estables para accesibilidad

Genera un ID estable entre servidor y cliente, ideal para `htmlFor`/`id` en componentes reutilizables:

```jsx
import { useId, useState } from "react";

export default function Campo({ label }) {
  const id = useId();
  const [valor, setValor] = useState("");

  return (
    <div>
      <label htmlFor={id}>{label}</label>
      <input id={id} value={valor} onChange={(e) => setValor(e.target.value)} />
    </div>
  );
}
```

❌ No uses `useId()` para `key` de listas (las keys deben venir de tus datos).

---

## ⚡ 4. `useTransition` y `useDeferredValue`

Permiten **no bloquear la interfaz** mientras React procesa una actualización pesada.

### `useTransition` → marcar una actualización como no urgente

```jsx
import { useState, useTransition } from "react";

export default function ListaFiltrable({ items }) {
  const [filtro, setFiltro] = useState("");
  const [isPending, startTransition] = useTransition();

  const onChange = (e) => {
    const value = e.target.value;
    setFiltro(value); // urgente: el input responde al instante
    startTransition(() => {
      // no urgente: el filtrado pesado puede interrumpirse
      aplicarFiltroPesado(value);
    });
  };

  return (
    <>
      <input value={filtro} onChange={onChange} />
      {isPending && <p>Actualizando resultados...</p>}
    </>
  );
}
```

### `useDeferredValue` → retrasar un valor derivado

Ver ejemplo completo en [[Modulo 9 - Optimización y buenas prácticas en React]].

---

## 🧨 5. Error Boundaries (capturar errores de render)

Los `try/catch` **no** capturan errores durante el render. Para eso existe un **Error Boundary**, que hoy se implementa fácil con la librería `react-error-boundary`:

```bash
npm install react-error-boundary
```

```jsx
import { ErrorBoundary } from "react-error-boundary";

function Fallback({ error, resetErrorBoundary }) {
  return (
    <div role="alert">
      <p>Algo salió mal: {error.message}</p>
      <button onClick={resetErrorBoundary}>Reintentar</button>
    </div>
  );
}

<ErrorBoundary FallbackComponent={Fallback}>
  <App />
</ErrorBoundary>
```

💡 También podés escribir una clase con `static getDerivedStateFromError` + `componentDidCatch`, pero la librería es más simple y flexible.

---

## 🆕 6. Lo nuevo de React 19 (panorama)

| Feature | Para qué sirve |
|---------|----------------|
| **Actions** | Funciones async pasadas a `action`/`formAction`: React maneja pendiente, errores y optimismo |
| `useActionState` | Manejar estado + pending de un envío de formulario |
| `useOptimistic` | Mostrar un cambio optimista antes de confirmar el servidor |
| `use()` | Leer Promesas o Context dentro del render (con `Suspense`) |
| `ref` como prop | Ya no hace falta `forwardRef` |
| `<title>` / `<meta>` en componentes | React los eleva al `<head>` |
| Server Components | Renderizado en servidor (requiere framework como Next.js o React Router v7) |

### Ejemplo: `useActionState`

```jsx
import { useActionState } from "react";

async function enviarComentario(prevState, formData) {
  const texto = formData.get("comentario");
  if (!texto?.trim()) return { error: "Escribí algo antes de enviar" };
  await fetch("/api/comentarios", {
    method: "POST",
    body: JSON.stringify({ texto }),
  });
  return { error: null, ok: true };
}

export default function FormComentario() {
  const [state, formAction, isPending] = useActionState(enviarComentario, { error: null });

  return (
    <form action={formAction}>
      <textarea name="comentario" />
      {state.error && <p role="alert">{state.error}</p>}
      {state.ok && <p>¡Comentario enviado!</p>}
      <button type="submit" disabled={isPending}>
        {isPending ? "Enviando..." : "Enviar"}
      </button>
    </form>
  );
}
```

> 📌 No necesitás `onSubmit` + `e.preventDefault()` + `useState` para el pending: las Actions lo resuelven por vos.

---

## 📡 7. Datos del servidor: TanStack Query

Para la mayoría de las apps reales, **no escribas tu propio `useFetch`** (ver [[Modulo 7 - Custom Hooks]]). TanStack Query resuelve caché, reintentos, loading/error, refetch al enfocar la pestaña y mutaciones:

```bash
npm install @tanstack/react-query
```

```jsx
import { QueryClient, QueryClientProvider, useQuery } from "@tanstack/react-query";

const queryClient = new QueryClient();

function Usuarios() {
  const { data, isLoading, error } = useQuery({
    queryKey: ["usuarios"],
    queryFn: async () => {
      const res = await fetch("https://jsonplaceholder.typicode.com/users");
      if (!res.ok) throw new Error("No se pudieron cargar los usuarios");
      return res.json();
    },
  });

  if (isLoading) return <p>Cargando...</p>;
  if (error) return <p role="alert">{error.message}</p>;

  return <ul>{data.map((u) => <li key={u.id}>{u.name}</li>)}</ul>;
}

export default function App() {
  return (
    <QueryClientProvider client={queryClient}>
      <Usuarios />
    </QueryClientProvider>
  );
}
```

---

## 🧪 Ejercicios

1. Refactorizá el `ListaCompras` del [[Modulo 2 - State]] usando `useReducer` con acciones `agregar`, `eliminar` y `vaciar`.
2. Agregá un `ErrorBoundary` alrededor de una vista que falle a propósito y probá el botón «Reintentar».
3. Reemplazá el `useFetch` del [[Modulo 7 - Custom Hooks]] por `useQuery` de TanStack Query y verificá el comportamiento al perder y recuperar el foco de la pestaña.

<details>
<summary>💡 Solución orientativa (ejercicio 1)</summary>

```jsx
function reducer(lista, action) {
  switch (action.type) {
    case "agregar": return [{ id: crypto.randomUUID(), texto: action.texto }, ...lista];
    case "eliminar": return lista.filter((i) => i.id !== action.id);
    case "vaciar": return [];
    default: return lista;
  }
}

const [lista, dispatch] = useReducer(reducer, []);
dispatch({ type: "agregar", texto: "Pan" });
```

</details>

---

## ✅ Resumen

| Hook / Herramienta | Qué resuelve |
|--------------------|--------------|
| `useReducer` | Lógica de estado compleja con acciones explícitas |
| `useRef` | Acceso al DOM o valor mutable sin re-render |
| `useId` | IDs únicos accesibles para labels |
| `useTransition` / `useDeferredValue` | Mantener la UI fluida en actualizaciones pesadas |
| `react-error-boundary` | Capturar errores de render |
| `useActionState` / `useOptimistic` | Formularios async con React 19 |
| TanStack Query | Estado del servidor con caché y mutaciones |

---

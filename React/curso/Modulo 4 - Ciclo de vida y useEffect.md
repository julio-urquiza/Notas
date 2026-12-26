# Módulo 4 — Ciclo de vida y `useEffect`

> 🎯 **Objetivo:** Entender cuándo se ejecuta el código de un componente y usar `useEffect` para efectos secundarios (fetch, timers, suscripciones) con limpieza correcta.  
> ⏱️ **Tiempo estimado:** 70 min  
> 🔗 **Anterior:** [[Modulo 3 - Props]] | **Siguiente:** [[Modulo 5 - Ruteo en React]]

---

## 🧠 1. Ciclo de vida de un componente

Todo componente pasa por tres etapas:

1. **Montaje (_Mounting_)** → aparece por primera vez en el DOM.
2. **Actualización (_Updating_)** → cambian sus props o su estado → vuelve a renderizarse.
3. **Desmontaje (_Unmounting_)** → se elimina del DOM (por ejemplo, al cambiar de ruta).

Antes, con _class components_, se usaban `componentDidMount`, `componentDidUpdate` y `componentWillUnmount`. Hoy, en componentes funcionales, **todo eso se maneja con hooks**, principalmente `useEffect`.

```text
Render → DOM actualizado → useEffect corre → (si cambian deps, cleanup + efecto) → desmontaje → cleanup final
```

---

## ⚙️ 2. ¿Qué es `useEffect`?

`useEffect` sincroniza tu componente con **algo externo** al render (una API, un timer, `window`, `localStorage`, una suscripción).

```jsx
import { useState, useEffect } from "react";

export default function Contador() {
  const [count, setCount] = useState(0);

  // Se ejecuta DESPUÉS de que React actualiza el DOM
  useEffect(() => {
    console.log("El componente se montó o se actualizó");
  });

  return (
    <div>
      <p>Has hecho clic {count} veces</p>
      <button onClick={() => setCount((prev) => prev + 1)}>Aumentar</button>
    </div>
  );
}
```

> ⚠️ **No es equivalente a `componentDidMount`:** el efecto corre **después del paint**, no de forma síncrona durante el render.

---

## 🧩 3. Controlar cuándo se ejecuta (array de dependencias)

| Array de dependencias | Cuándo corre el efecto |
|-----------------------|------------------------|
| *omitido* | En **cada render** |
| `[]` | **Solo al montar** (y al desmontar ejecuta el cleanup) |
| `[count]` | Al montar y **cuando cambia `count`** |

```jsx
// a) Cada render
useEffect(() => {
  console.log("Se ejecuta siempre");
});

// b) Solo al montar
useEffect(() => {
  console.log("Solo al montar el componente");
}, []);

// c) Cuando cambia una dependencia
useEffect(() => {
  console.log("El contador cambió:", count);
}, [count]);
```

💡 **Regla de oro:** incluí **todas** las variables reactivas (props, estado, funciones del componente) que uses dentro del efecto. Activá la regla `react-hooks/exhaustive-deps` de ESLint para que te avise.

### 🔁 ¿Por qué en desarrollo se ejecuta dos veces al montar?

Con `<StrictMode>` en `main.jsx`, React **monta → desmonta → vuelve a monta** en desarrollo para ayudarte a detectar efectos sin limpieza. En producción corre una sola vez. Por eso los efectos **deben ser idempotentes y limpiarse**.

---

## 🧹 4. Limpieza de efectos (`cleanup`)

Si el efecto crea algo que debe cerrarse, devolvé una función de limpieza. React la ejecuta **antes de volver a correr el efecto** y **al desmontar**.

```jsx
useEffect(() => {
  const intervalo = setInterval(() => {
    console.log("tick");
  }, 1000);

  // cleanup: se ejecuta al desmontar (o antes de re-ejecutar el efecto)
  return () => clearInterval(intervalo);
}, []);
```

Otros casos: `clearTimeout`, `removeEventListener`, `controller.abort()`, cerrar un `WebSocket` o desuscribirse de un observable.

---

## 🌐 5. Fetch de datos con loading, error y cancelación

### Versión completa y segura ✅

```jsx
import { useState, useEffect } from "react";

export default function Usuarios() {
  const [users, setUsers] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    // AbortController cancela la petición si el componente se desmonta
    // o si cambia la URL antes de que responda
    const controller = new AbortController();

    async function cargarUsuarios() {
      try {
        setLoading(true);
        setError(null);
        const res = await fetch("https://jsonplaceholder.typicode.com/users", {
          signal: controller.signal,
        });
        if (!res.ok) throw new Error(`Error HTTP ${res.status}`);
        const data = await res.json();
        setUsers(data);
      } catch (err) {
        // Ignoramos el error provocado por nuestra propia cancelación
        if (err.name !== "AbortError") setError(err.message);
      } finally {
        if (!controller.signal.aborted) setLoading(false);
      }
    }

    cargarUsuarios();
    return () => controller.abort();
  }, []);

  if (loading) return <p>Cargando usuarios...</p>;
  if (error) return <p role="alert">❌ Error: {error}</p>;

  return (
    <div>
      <h2>Lista de usuarios</h2>
      <ul>
        {users.map((u) => (
          <li key={u.id}>{u.name}</li>
        ))}
      </ul>
    </div>
  );
}
```

### Ejemplo adicional: tarjetas desde una API

```jsx
import { useState, useEffect } from "react";

export default function UsuariosAleatorios() {
  const [results, setResults] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    const controller = new AbortController();

    fetch("https://randomuser.me/api/?results=5", { signal: controller.signal })
      .then((res) => {
        if (!res.ok) throw new Error("Error en la respuesta del servidor");
        return res.json();
      })
      .then((data) => setResults(data.results))
      .catch((err) => {
        if (err.name !== "AbortError") setError(err.message);
      })
      .finally(() => {
        if (!controller.signal.aborted) setLoading(false);
      });

    return () => controller.abort();
  }, []);

  if (loading) return <p>Cargando usuarios...</p>;
  if (error) return <p role="alert">❌ Error: {error}</p>;

  return (
    <div>
      <h2>Usuarios</h2>
      <ul>
        {results.map((u) => (
          <li key={u.login.uuid}>
            <img src={u.picture.large} alt={`Foto de ${u.name.first} ${u.name.last}`} />
            <span>
              {u.name.title} {u.name.first} {u.name.last}
            </span>
          </li>
        ))}
      </ul>
    </div>
  );
}
```

> 📌 Notá las correcciones respecto a versiones anteriores de esta nota: el estado es un **array** (`[]`), se iteraba `user.results` sobre un objeto `{}`, faltaba la `key`, `<div>` estaba mal cerrado y el `<img>` no tenía `alt` descriptivo.

---

## ✅ 6. Buenas prácticas

- Incluí **todas las dependencias** que usa el efecto (`[id]` si hacés fetch de `/productos/${id}`).
- Usá **cleanup** para timers, event listeners, suscripciones y peticiones (`AbortController`).
- Manejá siempre **loading** y **errores** en peticiones de red.
- **No uses `useEffect` para calcular valores derivados** del estado: calculalos directamente en el render (o con `useMemo` si es costoso).

```jsx
// ❌ Innecesario: genera un render extra
const [total, setTotal] = useState(0);
useEffect(() => setTotal(items.length), [items]);

// ✅ Correcto: se deriva en el mismo render
const total = items.length;
```

- Dividí efectos grandes en efectos más pequeños y con una sola responsabilidad.
- Para datos remotos en apps reales, considerá **TanStack Query** (cache, reintentos, refetch, invalidación): ver [[Modulo 11 - Hooks avanzados y React moderno]].

---

## ✅ Resumen

| Concepto | Qué hace | Ejemplo |
|----------|----------|---------|
| `useEffect(fn)` | Corre después de cada render | Sin segundo argumento |
| `useEffect(fn, [])` | Solo al montar + cleanup al desmontar | Cargar datos iniciales |
| `useEffect(fn, [dep])` | Corre cuando cambia `dep` | Fetch según `id` |
| `return () => {...}` | Limpia recursos | `clearInterval`, `controller.abort()` |
| `StrictMode` | Doble montaje en dev para detectar bugs | Corregir con cleanup |

---

## ⚠️ Errores comunes

- **Bucle infinito:** poner estado en el array de dependencias y hacer `setState` dentro del efecto sin condición de salida.
- **Llamar `setState` sin cleanup** tras un fetch: si el componente se desmonta, React avisa de actualización sobre componente no montado.
- **Efecto con `[]` que usa una prop o variable de estado** → captura el valor inicial (*stale closure*).
- **Usar `useEffect` para sincronizar dos estados** cuando se puede derivar uno del otro.

---

## 🧪 Ejercicios

1. Creá un componente `Reloj` que muestre la hora actual actualizándola cada segundo y limpie el `setInterval` al desmontarse.
2. Modificá `Usuarios` para que vuelva a fetchear cuando cambie una prop `userId`, y cancelá la petición anterior con `AbortController`.
3. Agregá un listener de `keydown` que detecte la tecla `Escape` y remuévelo al desmontar.

<details>
<summary>💡 Solución orientativa (ejercicio 1)</summary>

```jsx
import { useState, useEffect } from "react";

export default function Reloj() {
  const [hora, setHora] = useState(() => new Date().toLocaleTimeString());

  useEffect(() => {
    const id = setInterval(() => {
      setHora(new Date().toLocaleTimeString());
    }, 1000);

    return () => clearInterval(id);
  }, []);

  return <p>🕒 {hora}</p>;
}
```

</details>

<details>
<summary>💡 Solución orientativa (ejercicio 3)</summary>

```jsx
useEffect(() => {
  function handleKeyDown(e) {
    if (e.key === "Escape") console.log("Escape presionado");
  }
  window.addEventListener("keydown", handleKeyDown);
  return () => window.removeEventListener("keydown", handleKeyDown);
}, []);
```

</details>

---

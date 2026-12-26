# Módulo 6 — Context API y Estado Global

> 🎯 **Objetivo:** Compartir datos globalmente sin prop drilling usando `createContext`, `Provider` y `useContext`, y saber cuándo conviene (y cuándo no).  
> ⏱️ **Tiempo estimado:** 55 min  
> 🔗 **Anterior:** [[Modulo 5 - Ruteo en React]] | **Siguiente:** [[Modulo 7 - Custom Hooks]]

---

## 🧠 1. El problema del _prop drilling_

En React los datos bajan por props:

```jsx
function App() {
  return <Hijo valor="Hola" />;
}
```

Pero si el mismo dato debe llegar a varios niveles (`App → Layout → Sidebar → Boton`), terminás reenviando la prop por componentes que **no la usan**:

```jsx
// ❌ Layout y Sidebar solo reenvían `valor`
function App() {
  return <Layout valor="Hola" />;
}
function Layout({ valor }) {
  return <Sidebar valor={valor} />;
}
function Sidebar({ valor }) {
  return <Boton valor={valor} />;
}
```

😩 Esto se llama **prop drilling** (perforar props). Antes de usar Context, evaluá **composición** (ver [[Modulo 3 - Props]]). Si el dato es verdaderamente global (tema, usuario, idioma, carrito), usá **Context API**.

---

## ⚙️ 2. Crear un Contexto

📄 `src/context/ThemeContext.jsx`

```jsx
import { createContext, useCallback, useContext, useMemo, useState } from "react";

export const ThemeContext = createContext(null);

export function ThemeProvider({ children }) {
  const [theme, setTheme] = useState("light");

  const toggleTheme = useCallback(() => {
    setTheme((prev) => (prev === "light" ? "dark" : "light"));
  }, []);

  // ✅ Memoizamos el value para no re-renderizar a todos los consumidores
  //    cuando el Provider se renderiza por otro motivo
  const value = useMemo(() => ({ theme, toggleTheme }), [theme, toggleTheme]);

  return <ThemeContext.Provider value={value}>{children}</ThemeContext.Provider>;
}

// ✅ Hook propio: mensaje claro si se usa fuera del Provider
export function useTheme() {
  const ctx = useContext(ThemeContext);
  if (!ctx) throw new Error("useTheme debe usarse dentro de <ThemeProvider>");
  return ctx;
}
```

👉 Este archivo:

- Crea el contexto (`createContext(null)`).
- Define el **estado global** (`theme`) y una acción (`toggleTheme`).
- Expone un hook `useTheme()` para consumirlo de forma segura y limpia.

> 💡 Separar `ThemeContext` (contexto) de `ThemeProvider` (lógica) permite organizar mejor el código y evitar importaciones circulares.

---

## 🧩 3. Envolver la aplicación con el Provider

📄 `src/main.jsx`

```jsx
import { StrictMode } from "react";
import { createRoot } from "react-dom/client";
import { ThemeProvider } from "./context/ThemeContext";
import App from "./App.jsx";

createRoot(document.getElementById("root")).render(
  <StrictMode>
    <ThemeProvider>
      <App />
    </ThemeProvider>
  </StrictMode>
);
```

Ahora **todos los componentes dentro de `<App />`** pueden acceder al tema sin recibir props.

---

## 🪄 4. Consumir el contexto

📄 `src/components/Navbar.jsx`

```jsx
import { useTheme } from "../context/ThemeContext";

export default function Navbar() {
  const { theme, toggleTheme } = useTheme();

  return (
    <nav
      style={{
        background: theme === "light" ? "#fff" : "#222",
        color: theme === "light" ? "#000" : "#fff",
        padding: "1rem",
      }}
    >
      <span>Modo: {theme}</span>
      <button onClick={toggleTheme} style={{ marginLeft: "1rem" }}>
        Cambiar tema
      </button>
    </nav>
  );
}
```

Y en `App.jsx`:

```jsx
import { useTheme } from "./context/ThemeContext";
import Navbar from "./components/Navbar";

export default function App() {
  const { theme } = useTheme();

  return (
    <div
      style={{
        minHeight: "100vh",
        background: theme === "light" ? "#f5f5f5" : "#111",
        color: theme === "light" ? "#111" : "#f5f5f5",
        transition: "0.3s",
      }}
    >
      <Navbar />
      <h1>Bienvenido a mi App</h1>
    </div>
  );
}
```

🔄 Todo cambia automáticamente cuando el usuario hace clic en «Cambiar tema».

### Bonus: persistir en `localStorage`

```jsx
const [theme, setTheme] = useState(() => {
  const guardado = localStorage.getItem("tema");
  return guardado === "dark" ? "dark" : "light";
});

useEffect(() => {
  localStorage.setItem("tema", theme);
  document.documentElement.dataset.theme = theme; // útil para CSS: [data-theme="dark"]
}, [theme]);
```

---

## ⚖️ 5. Cuándo usar Context (y cuándo no)

| ✅ Usá Context para | ❌ No uses Context para |
|---------------------|-------------------------|
| Tema claro/oscuro | Estado que solo usan 2 componentes cercanos |
| Usuario autenticado / permisos | Valores que cambian en cada tecla (ej. input) |
| Idioma, moneda, preferencias | Reemplazar *todas* las props (composición es más simple) |
| Carrito, notificaciones globales | Datos del servidor con cache → TanStack Query |

⚠️ **Rendimiento:** cuando cambia el `value` del Provider, **todos** los componentes que llaman `useContext` se re-renderizan. Para mitigarlo:

- Memoizá el `value` con `useMemo`.
- Separá **estado y acciones** en dos contextos si las acciones casi no cambian.
- Para estado muy frecuente o complejo, evaluá **Zustand** o **Redux Toolkit**.

---

## 💪 Ejercicio propuesto

Creá una app con Context API que tenga:

- Un **navbar** con botón para cambiar entre modo claro y oscuro.
- Una **tarjeta** y un **texto** que cambien de color automáticamente.
- Un **contador global** accesible desde dos componentes distintos sin props.
- Bonus: guardá el tema en `localStorage` para que se mantenga al recargar.

<details>
<summary>💡 Solución orientativa (persistencia + contador)</summary>

```jsx
// Dentro de AppProvider
const [theme, setTheme] = useState(() => localStorage.getItem("tema") ?? "light");
const [contador, setContador] = useState(0);

useEffect(() => localStorage.setItem("tema", theme), [theme]);

const value = useMemo(
  () => ({
    theme,
    toggleTheme: () => setTheme((p) => (p === "light" ? "dark" : "light")),
    contador,
    incrementar: () => setContador((p) => p + 1),
  }),
  [theme, contador]
);
```

> Nota: definir funciones inline dentro de `useMemo` funciona acá porque se regeneran solo cuando cambia `theme` o `contador`; para casos más grandes, extraelas con `useCallback`.

</details>

---

## ✅ Resumen

| Concepto | Qué hace |
|----------|----------|
| `createContext(null)` | Crea el contenedor del valor global |
| `<Context.Provider value={...}>` | Hace disponible el valor a sus descendientes |
| `useContext(Context)` | Lee el valor en cualquier componente hijo |
| `useTheme()` | Hook envolvente: valida el Provider y simplifica el uso |
| `useMemo` en `value` | Evita re-renders innecesarios de los consumidores |

---

## ⚠️ Errores comunes

- Usar `useContext` **fuera** del Provider → recibís `undefined` (por eso `createContext(null)` + validación).
- Crear `value={{ theme, toggleTheme }}` sin memoizar → nuevo objeto en cada render → re-render de todos los consumidores.
- Poner todo el estado de la app en un único Context → cuellos de botella de rendimiento.
- Confundir children con props: `<Hijo valor="Hola">` pasa `valor`, **no** `<Hijo valor="Hola">...</Hijo>` con etiquetas anidadas para simular props.

---

# Módulo 5 — Ruteo en React

> 🎯 **Objetivo:** Configurar React Router para crear SPAs con múltiples vistas, navegación sin recarga, rutas dinámicas, layouts y página 404.  
> ⏱️ **Tiempo estimado:** 60 min  
> 🔗 **Anterior:** [[Modulo 4 - Ciclo de vida y useEffect]] | **Siguiente:** [[Modulo 6 - Context API y Estado Global]]

---

## 🧭 1. ¿Qué es una SPA y por qué un router?

En una **SPA (_Single Page Application_)** hay un solo `index.html`. Al cambiar de "página", React **intercepta la URL** y renderiza otro componente **sin recargar el navegador** (manteniendo el estado y evitando parpadeos).

**React Router** (v6/v7) es la librería estándar. Se instala con:

```bash
npm install react-router-dom
```

> 📌 En React Router v7 también se recomienda el modo *data router* (`createBrowserRouter` + `RouterProvider`), pero `<BrowserRouter>` sigue siendo válido y es más simple para arrancar. Acá usamos `<BrowserRouter>`.

---

## 🧱 2. Configuración básica

### `src/main.jsx`

Envolvé la app con `BrowserRouter`:

```jsx
import { StrictMode } from "react";
import { createRoot } from "react-dom/client";
import { BrowserRouter } from "react-router-dom";
import App from "./App.jsx";

createRoot(document.getElementById("root")).render(
  <StrictMode>
    <BrowserRouter>
      <App />
    </BrowserRouter>
  </StrictMode>
);
```

### `src/App.jsx`

```jsx
import { Routes, Route } from "react-router-dom";
import Home from "./pages/Home";
import About from "./pages/About";
import NotFound from "./pages/NotFound";

export default function App() {
  return (
    <Routes>
      <Route path="/" element={<Home />} />
      <Route path="/about" element={<About />} />
      <Route path="*" element={<NotFound />} />
    </Routes>
  );
}
```

Cada `<Route>` asocia una **URL (`path`)** con un **componente (`element`)**. `<Routes>` elige la ruta que mejor coincide.

---

## 🧩 3. `<Route>` vs. `<Link>` (la diferencia clave)

| Componente | Qué hace | Ejemplo |
|------------|----------|---------|
| `<Route>` | **Define qué se muestra** según la URL | `<Route path="/about" element={<About />} />` |
| `<Link>` | **Permite navegar** a otra URL sin recargar | `<Link to="/about">Ir a About</Link>` |

> 🧠 Analogía: `<Route>` es el **mapa** del sitio ("si estás en `/about`, mostrá esta página"); `<Link>` es el **enlace** que te lleva ahí.

### Navegación con `Link`, `NavLink` y `useNavigate`

```jsx
import { Link, NavLink, useNavigate } from "react-router-dom";

export default function Navbar() {
  const navigate = useNavigate();

  return (
    <nav>
      {/* Link: navegación simple */}
      <Link to="/">Inicio</Link>

      {/* NavLink: agrega automáticamente la clase "active" cuando coincide la ruta */}
      <NavLink to="/about" className={({ isActive }) => (isActive ? "active" : "")}>
        Acerca de
      </NavLink>

      {/* Navegación programática: útil después de un login o submit */}
      <button onClick={() => navigate("/dashboard", { replace: true })}>
        Entrar al panel
      </button>
    </nav>
  );
}
```

💡 `replace: true` reemplaza la entrada en el historial, así el botón "Atrás" no vuelve al formulario de login.

⚠️ Usá siempre `<Link>` / `<NavLink>` en vez de `<a href="...">` para navegar dentro de la app: un `<a>` provoca una **recarga completa** y pierde el estado.

---

## 🧭 4. Rutas dinámicas (`useParams`)

```jsx
// App.jsx
<Route path="/productos/:id" element={<Producto />} />
```

```jsx
// pages/Producto.jsx
import { useParams } from "react-router-dom";

export default function Producto() {
  const { id } = useParams();

  return <h2>Detalle del producto #{id}</h2>;
}
```

Los parámetros siempre llegan como **string**: si necesitás un número, convertí con `Number(id)` y validá.

### Query params (`useSearchParams`)

Para URLs como `/productos?categoria=tech&orden=asc`:

```jsx
import { useSearchParams } from "react-router-dom";

const [searchParams, setSearchParams] = useSearchParams();
const categoria = searchParams.get("categoria") ?? "todas";

setSearchParams({ categoria: "tech", orden: "asc" });
```

---

## 🧱 5. Layouts y rutas anidadas (`Outlet`)

Un **layout** mantiene fijo el navbar/footer mientras cambia el contenido central:

```jsx
// src/App.jsx
import { Routes, Route, Outlet, NavLink, Link } from "react-router-dom";
import Home from "./pages/Home";
import Blog from "./pages/Blog";
import Articulo from "./pages/Articulo";
import NotFound from "./pages/NotFound";

function Layout() {
  return (
    <div>
      <nav>
        <NavLink to="/">Inicio</NavLink>{" "}
        <NavLink to="/blog">Blog</NavLink>
      </nav>
      <hr />
      <main>
        <Outlet /> {/* Aquí se renderiza la ruta hija */}
      </main>
      <footer>© Mi App</footer>
    </div>
  );
}

export default function App() {
  return (
    <Routes>
      <Route path="/" element={<Layout />}>
        <Route index element={<Home />} />          {/* "/" */}
        <Route path="blog" element={<Blog />} />    {/* "/blog" */}
        <Route path="blog/:slug" element={<Articulo />} />
        <Route path="*" element={<NotFound />} />   {/* 404 dentro del layout */}
      </Route>
    </Routes>
  );
}
```

> 📌 Las rutas hijas **no llevan `/` inicial** cuando están anidadas: `path="blog"` se resuelve como `/blog`.

---

## 🛡️ 6. Rutas protegidas (idea base)

Si una vista requiere login, envolvé el `element` con un componente que verifique la sesión:

```jsx
import { Navigate, useLocation } from "react-router-dom";
import { useAuth } from "../context/AuthContext";

function RutaPrivada({ children }) {
  const { usuario } = useAuth();
  const location = useLocation();

  if (!usuario) {
    // redirect guardando la ruta a la que quería ir
    return <Navigate to="/login" state={{ from: location }} replace />;
  }
  return children;
}

// <Route path="/dashboard" element={<RutaPrivada><Dashboard /></RutaPrivada>} />
```

---

## ✅ Resumen

| Concepto | Hook / Componente | Para qué sirve |
|----------|-------------------|----------------|
| Envolver la app | `<BrowserRouter>` | Habilita el contexto de rutas |
| Definir rutas | `<Routes>`, `<Route>` | Mapear URL → componente |
| Navegar | `<Link>`, `<NavLink>`, `useNavigate()` | Cambiar de vista sin recargar |
| Parámetros de URL | `useParams()` | `/productos/:id` |
| Query string | `useSearchParams()` | `?categoria=tech` |
| Layouts | `<Outlet />` | UI compartida entre rutas |
| 404 y redirección | `path="*"`, `<Navigate />` | Rutas no encontradas / auth |

---

## ⚠️ Errores comunes

- Usar `<a href>` en vez de `<Link>` → recarga completa de la app.
- Olvidar `<BrowserRouter>` en `main.jsx` → error *"useRoutes() may be used only in the context of a Router"*.
- Poner `<Routes>` alrededor de cada `<Route>` por separado → debe haber **un solo** `<Routes>` padre.
- Poner `/` al principio de una ruta anidada (`path="/blog"` dentro de un layout) → rompe el anidamiento.

---

## 🧪 Ejercicios

1. Creá 3 páginas (`Home`, `Productos`, `Contacto`) con un `Navbar` que use `NavLink` y resalte la ruta activa.
2. Agregá la ruta `/productos/:id` que muestre el ID y un botón «Volver» con `navigate(-1)`.
3. Envolvé todo en un `Layout` con `<Outlet />` y agregá una página 404.

<details>
<summary>💡 Solución orientativa (ejercicio 2)</summary>

```jsx
import { useParams, useNavigate } from "react-router-dom";

export default function Producto() {
  const { id } = useParams();
  const navigate = useNavigate();

  return (
    <div>
      <h2>Producto #{id}</h2>
      <button onClick={() => navigate(-1)}>← Volver</button>
    </div>
  );
}
```

</details>

---

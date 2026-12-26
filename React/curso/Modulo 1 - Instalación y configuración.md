# Módulo 1 — Instalación y configuración

> 🎯 **Objetivo:** Entender qué es React, crear un proyecto con Vite y dar los primeros pasos con JSX, componentes y props.  
> ⏱️ **Tiempo estimado:** 45 min  
> 🔗 **Siguiente:** [[Modulo 2 - State]]

---

## 🧩 1. ¿Qué es React y por qué usarlo?

**React** es una **biblioteca de JavaScript** desarrollada por **Meta (Facebook)** para construir **interfaces de usuario (UI)** de forma **rápida, modular y eficiente**.

🔹 **Ventajas principales:**

- **Componentes reutilizables:** cada parte de la interfaz (botones, formularios, tarjetas) es un componente independiente.
- **Virtual DOM:** React calcula los cambios y actualiza solo lo necesario en pantalla → mejora el rendimiento.
- **Unidireccionalidad de datos:** el flujo de datos va de padre a hijo, más fácil de rastrear y depurar.
- **Gran comunidad y ecosistema:** miles de librerías, herramientas y recursos.

👉 En resumen: React te permite crear aplicaciones web **rápidas, escalables y mantenibles**.

> 📌 React es una **biblioteca de UI**, no un framework completo: para rutas, datos o formularios se combinan librerías del ecosistema (React Router, TanStack Query, React Hook Form, etc.).

---

## ⚙️ 2. Instalación y configuración del entorno

### 📦 Requisitos

1. **Node.js 20.19+ o 22.12+** → [https://nodejs.org](https://nodejs.org/)  
   Verificá la versión con `node -v`.
2. **Editor recomendado:** [VS Code](https://code.visualstudio.com/)
3. **Navegador:** Chrome o Edge + extensión *React Developer Tools*
4. **Terminal:** Windows Terminal, PowerShell o bash

---

## 🚀 3. Crear tu primer proyecto con Vite

Hoy la mejor forma es con **Vite** (más liviano y rápido que Create React App, que está deprecado).

```bash
npm create vite@latest mi-app-react
```

Elegí:

```text
✔ Framework: › React
✔ Variant: › JavaScript
```

Después:

```bash
cd mi-app-react
npm install
npm run dev
```

🖥️ Abrí la URL que muestra la terminal (por defecto `http://localhost:5173`). ¡Listo! 🎉

### Comandos útiles

| Comando | Qué hace |
|---------|----------|
| `npm run dev` | Servidor de desarrollo con *hot reload* |
| `npm run build` | Genera la versión optimizada en `dist/` |
| `npm run preview` | Previsualiza el build localmente |
| `npm run lint` | Analiza el código con ESLint |

---

## 🗂️ 4. Estructura de carpetas y archivos

```text
mi-app-react/
├── index.html
├── package.json
├── vite.config.js
└── src/
    ├── main.jsx
    ├── App.jsx
    ├── App.css
    ├── assets/
    └── components/
```

📘 **Archivos clave:**

- `index.html` → el único HTML de la app; contiene `<div id="root"></div>`.
- `main.jsx` → punto de entrada: monta React en el DOM.
- `App.jsx` → componente raíz de la aplicación.
- `components/` → donde guardás tus componentes reutilizables.

### `src/main.jsx`

```jsx
import { StrictMode } from "react";
import { createRoot } from "react-dom/client";
import App from "./App.jsx";
import "./index.css";

createRoot(document.getElementById("root")).render(
  <StrictMode>
    <App />
  </StrictMode>
);
```

> 💡 `StrictMode` ayuda en desarrollo a detectar efectos con limpieza faltante y renders impuros. **No se ejecuta doble en producción** (ver [[Modulo 4 - Ciclo de vida y useEffect]]).

---

## 🧱 5. JSX: qué es y cómo funciona

**JSX (JavaScript XML)** es una extensión de JavaScript que te permite **escribir etiquetas parecidas a HTML dentro del código JS**.

```jsx
function App() {
  return <h1>Hola React 👋</h1>;
}

export default App;
```

👉 Aunque parezca HTML, JSX se compila a **JavaScript puro** (con Vite se usa el *automatic JSX runtime*, así que **no hace falta** `import React from "react"` solo por escribir JSX):

```js
// Concepto: así se transforma internamente
jsx("h1", { children: "Hola" });
// En versiones anteriores: React.createElement("h1", null, "Hola");
```

### Reglas de JSX

| Regla | Ejemplo |
|-------|---------|
| Etiquetas cerradas correctamente | `<img src="..." />` , `<input />` |
| Un solo elemento raíz | `<div>...</div>` o `<>...</>` (fragmento) |
| Atributos en **camelCase** | `className`, `htmlFor`, `tabIndex`, `onClick` |
| Expresiones JS entre `{}` | `<p>{2 + 2}</p>`, `<p>{nombre}</p>` |
| Comentarios | `{/* comentario en JSX */}` |

```jsx
function Saludo({ nombre }) {
  return (
    <>
      <h1>Hola, {nombre} 👋</h1>
      <p className="subtitulo">¿Cómo estás?</p>
    </>
  );
}
```

⚠️ En HTML se escribe `class` y `for`; en JSX se escribe **`className`** y **`htmlFor`** porque son propiedades de objetos JavaScript.

---

## ⚛️ 6. Componentes: función, props y retorno

Un **componente** es **una función que devuelve JSX**. Su nombre **siempre empieza con mayúscula** para que React lo distinga de una etiqueta HTML.

```jsx
function Saludo() {
  return <h2>¡Hola desde un componente!</h2>;
}

function App() {
  return (
    <div>
      <Saludo />
      <Saludo />
    </div>
  );
}

export default App;
```

### 📦 Props

Sirven para enviar datos de un componente padre a uno hijo:

```jsx
function Saludo({ nombre }) {
  return <h2>Hola {nombre} 👋</h2>;
}

function App() {
  return <Saludo nombre="Julio" />;
}

export default App;
```

Las props son **solo de lectura** (inmutables dentro del hijo). Ver más en [[Modulo 3 - Props]].

---

## ✅ Resumen

| Concepto | Qué es | Ejemplo |
|----------|--------|---------|
| Vite | Herramienta de build y dev server | `npm create vite@latest` |
| `main.jsx` | Punto de entrada, monta la app | `createRoot(...).render(<App />)` |
| JSX | Extensión JS que describe la UI | `<h1>{titulo}</h1>` |
| Componente | Función que devuelve JSX | `function Saludo() {...}` |
| Props | Datos que bajan del padre al hijo | `<Saludo nombre="Julio" />` |

---

## ⚠️ Errores comunes

- Usar `class` en vez de `className` → React lo ignora o marca error.
- Nombrar el componente en minúscula (`function saludo()`): React lo trata como etiqueta HTML y no lo renderiza.
- Olvidar el `export default` (o importar con el nombre equivocado).
- Instalar Node 18 y usar Vite 7 → actualizá Node a 20.19+ o 22.12+.

---

## 🧪 Ejercicios

1. Creá un componente `Tarjeta` que reciba `titulo` y `descripcion` por props y úsalo 3 veces en `App` con datos distintos.
2. Agregá un archivo `Tarjeta.css` y aplicá `className` para darle estilo.
3. Inspeccioná la página con *React Developer Tools* y verificá el árbol de componentes y sus props.

<details>
<summary>💡 Solución orientativa</summary>

```jsx
// src/components/Tarjeta.jsx
import "./Tarjeta.css";

export default function Tarjeta({ titulo, descripcion }) {
  return (
    <article className="tarjeta">
      <h3>{titulo}</h3>
      <p>{descripcion}</p>
    </article>
  );
}
```

```jsx
// src/App.jsx
import Tarjeta from "./components/Tarjeta";

export default function App() {
  return (
    <main>
      <h1>Mis tarjetas</h1>
      <Tarjeta titulo="React" descripcion="Biblioteca para interfaces" />
      <Tarjeta titulo="Vite" descripcion="Build tool ultrarrápido" />
      <Tarjeta titulo="JSX" descripcion="Sintaxis declarativa" />
    </main>
  );
}
```

</details>

---

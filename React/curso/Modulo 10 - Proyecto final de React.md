# Módulo 10 — Proyecto final: Gestor de Tareas

> 🎯 **Objetivo:** Integrar todo el curso construyendo una app funcional con **Context API**, **hooks**, **React Router**, **persistencia en `localStorage`**, filtros y accesibilidad.  
> ⏱️ **Tiempo estimado:** 120 min  
> 🔗 **Anterior:** [[Modulo 9 - Optimización y buenas prácticas en React]] | **Siguiente:** [[Modulo 11 - Hooks avanzados y React moderno]]

---

## 🧩 Funcionalidades

- ✅ Agregar tareas (sin duplicados vacíos)
- ✅ Marcarlas como completadas
- ✅ Eliminarlas y vaciar la lista
- ✅ Filtrar: *todas / activas / completadas*
- ✅ Guardarlas en `localStorage` (persisten al recargar)
- ✅ Usar rutas, hooks y Context API
- ✅ Contador de pendientes y manejo del estado vacío

---

## ⚙️ Paso 0: Crear el proyecto e instalar dependencias

```bash
npm create vite@latest gestor-tareas
cd gestor-tareas
npm install
npm install react-router-dom
npm install tailwindcss @tailwindcss/vite
```

Configurá Tailwind v4 según [[../../Tailwind/1.1-Instalacion Tailwind]]:

```js
// vite.config.js
import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";
import tailwindcss from "@tailwindcss/vite";

export default defineConfig({ plugins: [react(), tailwindcss()] });
```

```css
/* src/index.css */
@import "tailwindcss";
```

---

## 🏗️ Estructura del proyecto

```text
src/
 ├─ components/
 │   ├─ TaskForm.jsx
 │   └─ TaskItem.jsx
 ├─ context/
 │   └─ TaskContext.jsx
 ├─ hooks/
 │   └─ useLocalStorage.js       # ver Módulo 7
 ├─ pages/
 │   ├─ Home.jsx
 │   ├─ About.jsx
 │   └─ NotFound.jsx
 ├─ App.jsx
 └─ main.jsx
```

---

## ⚙️ Paso 1: Hook de persistencia

📄 `src/hooks/useLocalStorage.js` (reutilizamos el del [[Modulo 7 - Custom Hooks]]):

```js
import { useState, useEffect } from "react";

export function useLocalStorage(key, initialValue) {
  const [value, setValue] = useState(() => {
    try {
      const stored = localStorage.getItem(key);
      return stored !== null ? JSON.parse(stored) : initialValue;
    } catch {
      return initialValue;
    }
  });

  useEffect(() => {
    try {
      localStorage.setItem(key, JSON.stringify(value));
    } catch (err) {
      console.warn("No se pudo guardar:", err);
    }
  }, [key, value]);

  return [value, setValue];
}
```

---

## ⚙️ Paso 2: Contexto global (estado + acciones)

📄 `src/context/TaskContext.jsx`

```jsx
import { createContext, useCallback, useContext, useMemo } from "react";
import { useLocalStorage } from "../hooks/useLocalStorage";

export const TaskContext = createContext(null);

export function TaskProvider({ children }) {
  const [tasks, setTasks] = useLocalStorage("tareas", []);

  // ✅ actualizaciones funcionales: nunca usamos `tasks` del closure
  const addTask = useCallback((text) => {
    const limpio = text.trim();
    if (!limpio) return;
    setTasks((prev) => [
      { id: crypto.randomUUID(), text: limpio, completed: false },
      ...prev,
    ]);
  }, [setTasks]);

  const toggleTask = useCallback((id) => {
    setTasks((prev) =>
      prev.map((t) => (t.id === id ? { ...t, completed: !t.completed } : t))
    );
  }, [setTasks]);

  const deleteTask = useCallback((id) => {
    setTasks((prev) => prev.filter((t) => t.id !== id));
  }, [setTasks]);

  const clearTasks = useCallback(() => setTasks([]), [setTasks]);

  const value = useMemo(
    () => ({ tasks, addTask, toggleTask, deleteTask, clearTasks }),
    [tasks, addTask, toggleTask, deleteTask, clearTasks]
  );

  return <TaskContext.Provider value={value}>{children}</TaskContext.Provider>;
}

export function useTasks() {
  const ctx = useContext(TaskContext);
  if (!ctx) throw new Error("useTasks debe usarse dentro de <TaskProvider>");
  return ctx;
}
```

> 📌 Corrección importante: en la versión anterior de esta nota, `addTask`/`toggleTask`/`deleteTask` usaban `setTasks([...tasks, ...])`. Si dos acciones ocurren en el mismo tick, la segunda puede sobrescribir la primera (**estado obsoleto**). Con `setTasks(prev => ...)` siempre se parte del valor más reciente. Además, ahora las tareas **sí se guardan en `localStorage`**, como pedía el objetivo.

---

## ⚙️ Paso 3: Formulario para agregar tareas

📄 `src/components/TaskForm.jsx`

```jsx
import { useState } from "react";
import { useTasks } from "../context/TaskContext";

export default function TaskForm() {
  const [text, setText] = useState("");
  const { addTask } = useTasks();

  const handleSubmit = (e) => {
    e.preventDefault();
    if (!text.trim()) return;
    addTask(text);
    setText("");
  };

  return (
    <form onSubmit={handleSubmit} className="flex gap-2 my-4">
      <label htmlFor="nueva-tarea" className="sr-only">Nueva tarea</label>
      <input
        id="nueva-tarea"
        type="text"
        value={text}
        onChange={(e) => setText(e.target.value)}
        placeholder="Nueva tarea..."
        className="border px-2 py-1 rounded w-full"
      />
      <button type="submit" className="bg-blue-500 text-white px-4 rounded">
        Agregar
      </button>
    </form>
  );
}
```

---

## ⚙️ Paso 4: Ítem de tarea (accesible)

📄 `src/components/TaskItem.jsx`

```jsx
import { useTasks } from "../context/TaskContext";

export default function TaskItem({ task }) {
  const { toggleTask, deleteTask } = useTasks();

  return (
    <li className="flex justify-between items-center border-b py-2 gap-2">
      <label className="flex items-center gap-2 cursor-pointer flex-1">
        <input
          type="checkbox"
          checked={task.completed}
          onChange={() => toggleTask(task.id)}
        />
        <span className={task.completed ? "line-through text-gray-500" : ""}>
          {task.text}
        </span>
      </label>
      <button
        type="button"
        onClick={() => deleteTask(task.id)}
        aria-label={`Eliminar tarea: ${task.text}`}
        className="text-red-500"
      >
        ❌
      </button>
    </li>
  );
}
```

♿ Usar un `<input type="checkbox">` dentro de un `<label>` permite completar la tarea con **clic y teclado** (la versión anterior usaba un `onClick` sobre un `<span>`, inaccesible por teclado).

---

## ⚙️ Paso 5: Página principal con filtros

📄 `src/pages/Home.jsx`

```jsx
import { useMemo, useState } from "react";
import { useTasks } from "../context/TaskContext";
import TaskForm from "../components/TaskForm";
import TaskItem from "../components/TaskItem";

const FILTROS = [
  { key: "todas", label: "Todas" },
  { key: "activas", label: "Activas" },
  { key: "completadas", label: "Completadas" },
];

export default function Home() {
  const { tasks, clearTasks } = useTasks();
  const [filtro, setFiltro] = useState("todas");

  const visibles = useMemo(() => {
    if (filtro === "activas") return tasks.filter((t) => !t.completed);
    if (filtro === "completadas") return tasks.filter((t) => t.completed);
    return tasks;
  }, [tasks, filtro]);

  const pendientes = tasks.filter((t) => !t.completed).length;

  return (
    <div className="p-4 max-w-md mx-auto">
      <h1 className="text-2xl font-bold mb-2">Gestor de Tareas ✅</h1>
      <p className="text-sm text-gray-600 mb-4">
        {pendientes} pendiente{pendientes === 1 ? "" : "s"} de {tasks.length}
      </p>

      <TaskForm />

      <div className="flex gap-2 mb-4">
        {FILTROS.map(({ key, label }) => (
          <button
            key={key}
            type="button"
            onClick={() => setFiltro(key)}
            className={`px-3 py-1 rounded border ${
              filtro === key ? "bg-blue-500 text-white" : ""
            }`}
          >
            {label}
          </button>
        ))}
      </div>

      {visibles.length === 0 ? (
        <p className="text-gray-500">No hay tareas para mostrar.</p>
      ) : (
        <ul>
          {visibles.map((task) => (
            <TaskItem key={task.id} task={task} />
          ))}
        </ul>
      )}

      {tasks.length > 0 && (
        <button
          type="button"
          onClick={clearTasks}
          className="mt-4 text-sm text-red-500"
        >
          Vaciar todas las tareas
        </button>
      )}
    </div>
  );
}
```

---

## ⚙️ Paso 6: Páginas secundarias

📄 `src/pages/About.jsx`

```jsx
export default function About() {
  return (
    <div className="p-4 max-w-md mx-auto">
      <h1 className="text-2xl font-bold mb-4">Acerca de</h1>
      <p>Esta app fue creada con React + Context API + Custom Hooks + React Router.</p>
    </div>
  );
}
```

📄 `src/pages/NotFound.jsx`

```jsx
import { Link } from "react-router-dom";

export default function NotFound() {
  return (
    <div className="p-4 max-w-md mx-auto">
      <h1 className="text-2xl font-bold">404 — Página no encontrada</h1>
      <Link to="/" className="text-blue-500 underline">Volver al inicio</Link>
    </div>
  );
}
```

---

## ⚙️ Paso 7: Rutas y Provider

📄 `src/App.jsx`

```jsx
import { BrowserRouter as Router, Routes, Route, NavLink } from "react-router-dom";
import { TaskProvider } from "./context/TaskContext";
import Home from "./pages/Home";
import About from "./pages/About";
import NotFound from "./pages/NotFound";

export default function App() {
  return (
    <TaskProvider>
      <Router>
        <nav className="flex gap-4 p-4 bg-gray-100">
          <NavLink to="/" end className={({ isActive }) => (isActive ? "font-bold" : "")}>
            Inicio
          </NavLink>
          <NavLink to="/about" className={({ isActive }) => (isActive ? "font-bold" : "")}>
            Acerca de
          </NavLink>
        </nav>
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/about" element={<About />} />
          <Route path="*" element={<NotFound />} />
        </Routes>
      </Router>
    </TaskProvider>
  );
}
```

📄 `src/main.jsx`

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

---

## 🎯 Checklist final

- [ ] Puedo agregar, completar y eliminar tareas.
- [ ] Recargo la página y las tareas siguen ahí (`localStorage`).
- [ ] Los filtros funcionan y no rompen la `key` de cada tarea.
- [ ] Navego entre `/`, `/about` y una ruta inexistente (404) sin recargar.
- [ ] Puedo usar el teclado (Tab + Espacio) para marcar y borrar tareas.
- [ ] `npm run build` termina sin errores.

## 🚀 Extensiones opcionales

1. **Editar** el texto de una tarea existente (`onEdit` + input en `TaskItem`).
2. **Reordenar** tareas con drag & drop.
3. **Tema claro/oscuro** reutilizando el `ThemeContext` del [[Modulo 6 - Context API y Estado Global]].
4. **Tests** de `TaskContext` y `TaskForm` con Vitest + Testing Library: [[Modulo 12 - Testing y despliegue]].

---

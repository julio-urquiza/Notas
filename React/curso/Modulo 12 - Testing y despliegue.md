# Módulo 12 — Testing y despliegue

> 🎯 **Objetivo:** Escribir pruebas de componentes con Vitest + React Testing Library, generar el build de producción y publicar la app.  
> ⏱️ **Tiempo estimado:** 70 min  
> 🔗 **Anterior:** [[Modulo 11 - Hooks avanzados y React moderno]]

---

## 🧪 1. Instalación y configuración

```bash
npm install -D vitest jsdom @testing-library/react @testing-library/user-event @testing-library/jest-dom
```

En `vite.config.js`:

```js
import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

export default defineConfig({
  plugins: [react()],
  test: {
    environment: "jsdom",
    setupFiles: ["./src/test/setup.js"],
    globals: true,
  },
});
```

📄 `src/test/setup.js`:

```js
import "@testing-library/jest-dom/vitest";
```

En `package.json`:

```json
{
  "scripts": {
    "test": "vitest",
    "test:run": "vitest run"
  }
}
```

---

## ✅ 2. Principios de React Testing Library

> *«Probá tu componente como lo usa una persona, no como implementa el código.»*

| ✅ Hacé | ❌ Evitá |
|---------|----------|
| `screen.getByRole("button", { name: /sumar/i })` | `container.querySelector(".btn")` |
| `screen.getByLabelText("Nombre")` | `getByTestId("input-1")` salvo necesidad |
| `userEvent.setup()` para simular interacción | `fireEvent` para casos simples |
| `await screen.findByText("Cargando...")` para async | `await new Promise(r => setTimeout(r, 500))` |
| Probar comportamiento visible | Probar estado interno o variables privadas |

---

## 🧩 3. Ejemplo: testear un componente con estado

📄 `src/components/Contador.jsx`

```jsx
import { useState } from "react";

export default function Contador() {
  const [count, setCount] = useState(0);
  return (
    <div>
      <p>Contador: {count}</p>
      <button onClick={() => setCount((prev) => prev + 1)}>Sumar</button>
    </div>
  );
}
```

📄 `src/components/Contador.test.jsx`

```jsx
import { render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { describe, it, expect } from "vitest";
import Contador from "./Contador";

describe("Contador", () => {
  it("arranca en 0 y suma 1 al hacer clic", async () => {
    const user = userEvent.setup();
    render(<Contador />);

    expect(screen.getByText("Contador: 0")).toBeInTheDocument();

    await user.click(screen.getByRole("button", { name: "Sumar" }));

    expect(screen.getByText("Contador: 1")).toBeInTheDocument();
  });
});
```

Ejecutá con `npm run test:run`.

---

## 🧩 4. Ejemplo: testear un componente que usa Context

Cuando un componente llama `useTasks()`, envolvelo con su `TaskProvider` (o mockeá el hook):

```jsx
import { render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { describe, it, expect, beforeEach } from "vitest";
import { TaskProvider } from "../context/TaskContext";
import TaskForm from "./TaskForm";

describe("TaskForm", () => {
  beforeEach(() => {
    localStorage.clear();
  });

  it("agrega una tarea y limpia el input", async () => {
    const user = userEvent.setup();
    render(
      <TaskProvider>
        <TaskForm />
      </TaskProvider>
    );

    await user.type(screen.getByLabelText("Nueva tarea"), "Estudiar tests");
    await user.click(screen.getByRole("button", { name: "Agregar" }));

    expect(screen.getByLabelText("Nueva tarea")).toHaveValue("");
    expect(localStorage.getItem("tareas")).toContain("Estudiar tests");
  });

  it("no agrega tareas vacías", async () => {
    const user = userEvent.setup();
    render(
      <TaskProvider>
        <TaskForm />
      </TaskProvider>
    );

    await user.click(screen.getByRole("button", { name: "Agregar" }));
    expect(localStorage.getItem("tareas")).toBeNull();
  });
});
```

> 💡 Para tests de componentes con `react-router-dom`, usá `MemoryRouter` en vez de `BrowserRouter`.

---

## 🧩 5. Prueba de un fetch (async)

```jsx
import { render, screen } from "@testing-library/react";
import { describe, it, expect, vi, afterEach } from "vitest";
import Usuarios from "./Usuarios";

describe("Usuarios", () => {
  afterEach(() => vi.restoreAllMocks());

  it("muestra los usuarios recibidos", async () => {
    global.fetch = vi.fn(() =>
      Promise.resolve({
        ok: true,
        json: () => Promise.resolve([{ id: 1, name: "Ada Lovelace" }]),
      })
    );

    render(<Usuarios />);
    expect(screen.getByText(/cargando/i)).toBeInTheDocument();
    expect(await screen.findByText("Ada Lovelace")).toBeInTheDocument();
  });
});
```

---

## 📦 6. Build y variables de entorno

```bash
npm run lint       # si configuraste ESLint
npm run test:run   # pruebas
npm run build      # genera /dist optimizado
npm run preview    # prueba /dist localmente
```

### Variables de entorno en Vite

Solo las variables prefijadas con `VITE_` se exponen al cliente:

```env
# .env.local (no commitear)
VITE_API_URL=https://api.miapp.com
```

```js
const url = import.meta.env.VITE_API_URL;
```

⚠️ **Nunca** pongas secretos (tokens, contraseñas) en `VITE_*`: todo lo que viaja al bundle del navegador es público.

---

## 🚀 7. Despliegue

| Plataforma | Pasos |
|------------|-------|
| **Vercel** | `npm i -g vercel` → `vercel` → build `npm run build`, output `dist` |
| **Netlify** | Conectar repo → build `npm run build`, publish `dist` |
| **GitHub Pages** | `base: "/mi-repo/"` en `vite.config.js` + workflow de GitHub Actions |

> 📌 Si usás `BrowserRouter` y recargás una ruta como `/about`, el hosting debe redirigir todas las rutas a `index.html` (SPA fallback). Vercel y Netlify lo hacen automáticamente; en GitHub Pages conviene usar `HashRouter` o configurar un `404.html`.

---

## ✅ Checklist del curso completo

- [ ] Creé proyectos con Vite y entiendo `main.jsx`, `App.jsx` y JSX.
- [ ] Manejo `useState` con actualizadores funcionales e inmutabilidad.
- [ ] Separo estado y callbacks entre padres e hijos (`props`, composición).
- [ ] Uso `useEffect` con dependencias correctas y cleanup.
- [ ] Configuro rutas, parámetros, layouts y 404.
- [ ] Comparto estado global con Context sin abusar de él.
- [ ] Creo custom hooks reutilizables.
- [ ] Valido formularios con `react-hook-form` + Yup/Zod y accesibilidad.
- [ ] Mido antes de optimizar con `memo`, `useMemo`, `useCallback` y `lazy`.
- [ ] Terminé el [[Modulo 10 - Proyecto final de React]] con persistencia.
- [ ] Conozco `useReducer`, `useRef`, React 19 y TanStack Query.
- [ ] Escribo tests y sé generar y publicar un build.

---

## 🧪 Ejercicios

1. Agregá un test para el botón «Reiniciar» del `Contador`.
2. Probá el filtro «Activas» de `Home` en el proyecto final: agregá dos tareas, completá una y verificá que solo quede la activa.
3. Generá el build de producción (`npm run build`) y previsualizalo con `npm run preview`.

<details>
<summary>💡 Solución orientativa (ejercicio 1)</summary>

```jsx
it("vuelve a 0 al presionar Reiniciar", async () => {
  const user = userEvent.setup();
  render(<Contador />);
  await user.click(screen.getByRole("button", { name: "Sumar" }));
  await user.click(screen.getByRole("button", { name: "Reiniciar" }));
  expect(screen.getByText("Contador: 0")).toBeInTheDocument();
});
```

</details>

---

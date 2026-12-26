# ⚛️ Curso de React

> Guía progresiva para aprender React desde cero hasta construir una aplicación completa, con ejemplos ejecutables, buenas prácticas y ejercicios resueltos.
>
> Está pensada para abrirse en **Obsidian** (usamos enlaces internos de Obsidian y bloques plegables `<details>`).

---

## 🧭 Ruta de aprendizaje

| # | Módulo | Temas clave | Tiempo |
|---|--------|-------------|--------|
| 1 | [[Modulo 1 - Instalación y configuración]] | React, Vite, JSX, componentes, props | 45 min |
| 2 | [[Modulo 2 - State]] | `useState`, eventos, condicionales, listas, `key` | 60 min |
| 3 | [[Modulo 3 - Props]] | Flujo unidireccional, callbacks, composición, prop drilling | 50 min |
| 4 | [[Modulo 4 - Ciclo de vida y useEffect]] | Montaje/actualización/desmontaje, cleanup, fetch, `StrictMode` | 70 min |
| 5 | [[Modulo 5 - Ruteo en React]] | React Router, `Link`/`NavLink`, parámetros, layouts, 404 | 60 min |
| 6 | [[Modulo 6 - Context API y Estado Global]] | `createContext`, `useContext`, Providers, cuándo no usarlo | 55 min |
| 7 | [[Modulo 7 - Custom Hooks]] | `useLocalStorage`, `useFetch`, reglas de hooks, cancelación | 60 min |
| 8 | [[Modulo 8 - Formularios y Validaciones en React]] | Inputs controlados, `react-hook-form`, Yup, accesibilidad | 90 min |
| 9 | [[Modulo 9 - Optimización y buenas prácticas en React]] | `memo`, `useMemo`, `useCallback`, `lazy`, perfilado | 60 min |
| 10 | [[Modulo 10 - Proyecto final de React]] | App completa: Context + Router + persistencia + filtros | 120 min |
| 11 | [[Modulo 11 - Hooks avanzados y React moderno]] | `useReducer`, `useRef`, `useTransition`, React 19, TanStack Query | 75 min |
| 12 | [[Modulo 12 - Testing y despliegue]] | Vitest, React Testing Library, build, deploy | 70 min |

**Tiempo total estimado:** ~12 a 15 horas, incluyendo ejercicios.

---

## ✅ Prerrequisitos

- JavaScript moderno: `const`/`let`, funciones flecha, desestructuración, spread, `.map()`/`.filter()`, promesas/`async-await`, módulos ES (`import`/`export`).
- **Node.js 20.19+ o 22.12+** (requerido por Vite 7). Verificá con `node -v`.
- [VS Code](https://code.visualstudio.com/) (extensión recomendada: *ESLint* + *Prettier*).
- Navegador Chrome/Edge con DevTools y la extensión *React Developer Tools*.

---

## 📌 Cómo usar cada módulo

1. Leé la **teoría** y ejecutá los ejemplos en tu propio proyecto.
2. Probá a romper el código a propósito: es la mejor forma de entender los mensajes de error.
3. Resolvé los **ejercicios** antes de abrir la solución plegable (`💡 Solución orientativa`).
4. Al terminar, tildá la checklist del módulo.
5. Complementá con las notas de clase: [[../clase1/0-Instalacion|Clase 1]] y [[../clase2/1-Hooks y asincronia|Clase 2]].

### Convenciones del curso

- Todo el código está en **JSX** con la sintaxis moderna de Vite (no hace falta `import React` salvo que uses `React.memo` o `React.Children`).
- Actualizaciones de estado con **función actualizadora** (`setX(prev => ...)`) para evitar valores obsoletos.
- `key` estable basada en **IDs**, nunca el índice del array cuando la lista puede cambiar.
- Efectos con **limpieza** (`cleanup`) cuando haya timers, listeners o peticiones.

---

## 🏗️ Proyectos progresivos

| Momento | Proyecto | Módulos que practica |
|---------|----------|----------------------|
| Módulo 1–3 | `Twitter Follow Card` (ver [[../clase1/8-Twitter Follow Card]]) | JSX, props, composición |
| Módulo 2 | Contador + Lista de compras | `useState`, eventos, listas |
| Módulo 4 | Consumidor de API con loading/error | `useEffect`, cleanup |
| Módulo 8 | Formulario de registro validado | Controlled inputs, RHF + Yup |
| Módulo 10 | **Gestor de tareas completo** | Todo el curso |

---

## 📚 Recursos oficiales

- [Documentación oficial de React (español)](https://es.react.dev/)
- [Aprende React](https://es.react.dev/learn)
- [React Router](https://reactrouter.com/)
- [React Hook Form](https://react-hook-form.com/)
- [Yup](https://github.com/jquense/yup)
- [TanStack Query](https://tanstack.com/query/latest)
- [Vitest](https://vitest.dev/) · [Testing Library](https://testing-library.com/docs/react-testing-library/intro/)

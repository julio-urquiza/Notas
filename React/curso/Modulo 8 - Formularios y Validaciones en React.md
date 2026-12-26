# Módulo 8 — Formularios y Validaciones en React

> 🎯 **Objetivo:** Manejar inputs controlados, validar formularios de forma manual y con `react-hook-form` + Yup, y aplicar accesibilidad básica.  
> ⏱️ **Tiempo estimado:** 90 min  
> 🔗 **Anterior:** [[Modulo 7 - Custom Hooks]] | **Siguiente:** [[Modulo 9 - Optimización y buenas prácticas en React]]

---

## 🧩 1. Inputs controlados

Un **input controlado** es aquel cuyo **valor viene del estado** de React. El input no guarda su valor internamente: React es la *fuente de verdad*.

```jsx
import { useState } from "react";

export default function FormularioSimple() {
  const [nombre, setNombre] = useState("");

  const handleSubmit = (e) => {
    e.preventDefault(); // ⚠️ sin esto la página se recarga
    console.log("Nombre:", nombre);
  };

  return (
    <form onSubmit={handleSubmit}>
      <label htmlFor="nombre">Nombre</label>
      <input
        id="nombre"
        type="text"
        placeholder="Tu nombre"
        value={nombre}
        onChange={(e) => setNombre(e.target.value)}
      />
      <button type="submit">Enviar</button>
    </form>
  );
}
```

🧠 El `value` sale del estado y `onChange` lo actualiza. Eso permite a React **saber exactamente qué hay escrito** en cada campo, validar en vivo o limpiarlo después de enviar.

---

## 🧱 2. Formularios con múltiples campos

Agrupá los campos en **un solo objeto de estado**:

```jsx
import { useState } from "react";

export default function FormularioMultiple() {
  const [form, setForm] = useState({ nombre: "", email: "" });

  const handleChange = (e) => {
    const { name, value } = e.target;
    // ✅ actualización funcional: nunca mutamos `form`
    setForm((prev) => ({ ...prev, [name]: value }));
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    console.log(form);
  };

  return (
    <form onSubmit={handleSubmit}>
      <input name="nombre" placeholder="Nombre" value={form.nombre} onChange={handleChange} />
      <input name="email" placeholder="Email" value={form.email} onChange={handleChange} />
      <button type="submit">Enviar</button>
    </form>
  );
}
```

👉 Notá cómo `[name]` actualiza dinámicamente la clave correspondiente del objeto.  
⚠️ En la versión anterior de esta nota faltaba `value={form.nombre}`: sin eso los inputs quedaban **no controlados** y no reflejaban el estado.

---

## ✅ 3. Validaciones manuales

Podés validar dentro del `handleSubmit` (o en vivo con `onBlur`):

```jsx
const handleSubmit = (e) => {
  e.preventDefault();
  const errores = {};

  if (!form.nombre.trim()) errores.nombre = "El nombre es obligatorio";
  if (!/^\S+@\S+\.\S+$/.test(form.email)) errores.email = "Email inválido";

  if (Object.keys(errores).length > 0) {
    setErrores(errores);
    return;
  }
  setErrores({});
  console.log("Formulario válido:", form);
};
```

Sirve para formularios chicos. Para formularios grandes, conviene delegar la validación a una librería.

---

## ⚡ 4. `react-hook-form`: validaciones profesionales

Instalación:

```bash
npm install react-hook-form
```

```jsx
import { useForm } from "react-hook-form";

export default function FormReactHook() {
  const {
    register,
    handleSubmit,
    formState: { errors, isSubmitting },
  } = useForm();

  const onSubmit = (data) => console.log(data);

  return (
    <form onSubmit={handleSubmit(onSubmit)} noValidate>
      <label htmlFor="nombre">Nombre</label>
      <input
        id="nombre"
        {...register("nombre", { required: "El nombre es obligatorio" })}
        aria-invalid={Boolean(errors.nombre)}
      />
      {errors.nombre && <p role="alert">{errors.nombre.message}</p>}

      <label htmlFor="email">Email</label>
      <input
        id="email"
        {...register("email", {
          required: "El email es obligatorio",
          pattern: {
            value: /^\S+@\S+\.\S+$/,
            message: "Email inválido",
          },
        })}
        aria-invalid={Boolean(errors.email)}
      />
      {errors.email && <p role="alert">{errors.email.message}</p>}

      <button type="submit" disabled={isSubmitting}>Enviar</button>
    </form>
  );
}
```

✅ **`react-hook-form`:**

- No requiere `useState` para cada input (menos re-renders).
- Valida automáticamente y expone `errors`.
- Da `isSubmitting`, `isDirty`, `isValid`, `reset()`, `watch()`, `setValue()`.

---

## 🧮 5. Validaciones con Yup (esquemas)

Para reglas más avanzadas y declarativas:

```bash
npm install @hookform/resolvers yup
```

```jsx
import { useForm } from "react-hook-form";
import { yupResolver } from "@hookform/resolvers/yup";
import * as yup from "yup";

const schema = yup.object({
  nombre: yup.string().trim().required("El nombre es obligatorio"),
  email: yup.string().email("Email inválido").required("El email es obligatorio"),
  edad: yup
    .number()
    .transform((valor, original) => (original === "" ? undefined : valor))
    .typeError("La edad debe ser un número")
    .integer("La edad debe ser un número entero")
    .min(18, "Tenés que ser mayor de 18")
    .max(99, "Edad máxima: 99")
    .required("La edad es obligatoria"),
});

export default function FormYup() {
  const {
    register,
    handleSubmit,
    formState: { errors },
  } = useForm({ resolver: yupResolver(schema) });

  const onSubmit = (data) => console.log("Datos validados:", data);

  return (
    <form onSubmit={handleSubmit(onSubmit)} noValidate>
      <label htmlFor="nombre">Nombre</label>
      <input id="nombre" {...register("nombre")} />
      {errors.nombre && <p role="alert">{errors.nombre.message}</p>}

      <label htmlFor="email">Email</label>
      <input id="email" type="email" {...register("email")} />
      {errors.email && <p role="alert">{errors.email.message}</p>}

      <label htmlFor="edad">Edad</label>
      <input id="edad" type="number" {...register("edad")} />
      {errors.edad && <p role="alert">{errors.edad.message}</p>}

      <button type="submit">Enviar</button>
    </form>
  );
}
```

🧠 `Yup` define las reglas en un **esquema** separado del JSX: ideal para formularios grandes y para reutilizar las mismas validaciones en el backend.

> 💡 Alternativa muy usada hoy: **Zod** (`@hookform/resolvers/zod`), con inferencia de tipos para TypeScript.

---

## ♿ 6. Accesibilidad en formularios

- Todo input debe tener un `<label htmlFor="id">` con el mismo `id` del input (no uses solo `placeholder`).
- Mostrá errores con `role="alert"` y marcá el campo con `aria-invalid`.
- Usá `type="submit"` en el botón principal y `type="button"` en los demás.
- `noValidate` desactiva la validación nativa del navegador para que manejen tus mensajes de error (sin romper la accesibilidad si tenés labels + roles).

---

## 💪 Ejercicio propuesto

1. Creá un formulario con campos: `nombre`, `email`, `edad`.
2. Usá `react-hook-form` con `Yup` para validar:
   - `nombre`: requerido, mínimo 2 caracteres
   - `email`: formato válido
   - `edad`: número entre 18 y 99
3. Mostrá mensajes de error debajo de cada input con `role="alert"`.
4. Al enviar, mostrale al usuario los datos validados en pantalla.

<details>
<summary>💡 Solución orientativa</summary>

```jsx
import { useState } from "react";
import { useForm } from "react-hook-form";
import { yupResolver } from "@hookform/resolvers/yup";
import * as yup from "yup";

const schema = yup.object({
  nombre: yup.string().trim().min(2, "Mínimo 2 caracteres").required("El nombre es obligatorio"),
  email: yup.string().email("Email inválido").required("El email es obligatorio"),
  edad: yup
    .number()
    .transform((v, original) => (original === "" ? undefined : v))
    .typeError("La edad debe ser un número")
    .min(18, "Mínimo 18 años")
    .max(99, "Máximo 99 años")
    .required("La edad es obligatoria"),
});

export default function Registro() {
  const [enviado, setEnviado] = useState(null);
  const { register, handleSubmit, reset, formState: { errors } } = useForm({
    resolver: yupResolver(schema),
  });

  return (
    <form onSubmit={handleSubmit((data) => { setEnviado(data); reset(); })} noValidate>
      <label htmlFor="nombre">Nombre</label>
      <input id="nombre" {...register("nombre")} aria-invalid={!!errors.nombre} />
      {errors.nombre && <p role="alert">{errors.nombre.message}</p>}

      <label htmlFor="email">Email</label>
      <input id="email" type="email" {...register("email")} aria-invalid={!!errors.email} />
      {errors.email && <p role="alert">{errors.email.message}</p>}

      <label htmlFor="edad">Edad</label>
      <input id="edad" type="number" {...register("edad")} aria-invalid={!!errors.edad} />
      {errors.edad && <p role="alert">{errors.edad.message}</p>}

      <button type="submit">Registrarme</button>
      {enviado && <pre>{JSON.stringify(enviado, null, 2)}</pre>}
    </form>
  );
}
```

</details>

---

## 📌 Deep dive: desglose de la sintaxis de React Hook Form

Estas tres líneas generan dudas frecuentes; las vemos paso a paso.

### A. `{errors.nombre && <p>{errors.nombre.message}</p>}`

Es **renderizado condicional** con `&&`.

1. **`errors`** viene de `formState` en `useForm()` y contiene los errores por campo:

   ```js
   errors = {
     nombre: { type: "required", message: "El nombre es obligatorio" },
   };
   ```

2. **`errors.nombre`** es `undefined` si no hay error, o un objeto si lo hay.
3. **`&&`** evalúa: si la condición es _truthy_, renderiza el elemento a la derecha; si es falsy, React no muestra nada.
   - ⚠️ Cuidado con valores `0`: `{cantidad && <p>...</p>}` imprime `0`. Usá `{cantidad > 0 && ...}`.
4. **`<p>{errors.nombre.message}</p>`** muestra el mensaje de error.

> En resumen: *«Si hay un error en `nombre`, mostrá su mensaje; si no, no muestres nada».*

### B. `{...register("nombre", { required: "El nombre es obligatorio" })}`

1. **`register()`** es la función que conecta un input con React Hook Form: lee su valor, detecta cambios, valida y expone errores.
2. **`"nombre"`** es el nombre del campo que identifica la entrada internamente (`register("email")`, `register("password")`, ...).
3. **Segundo argumento** → objeto de reglas de validación (`required`, `minLength`, `pattern`, `validate`, ...).
4. **`...` (spread operator)** inyecta las props que devuelve `register()`:

   ```js
   { name: "nombre", onChange: ƒ, onBlur: ƒ, ref: ƒ }
   ```

   Entonces:

   ```jsx
   <input {...register("nombre", { required: "El nombre es obligatorio" })} />
   ```

   es equivalente a:

   ```jsx
   <input
     name="nombre"
     onChange={...}
     onBlur={...}
     ref={...}
   />
   ```

   Así el input queda conectado sin escribir `useState` ni `onChange` manuales.

### C. `formState: { errors }`

Aparece dentro de una **desestructuración anidada** del objeto devuelto por `useForm()`:

```js
const { register, handleSubmit, formState: { errors } } = useForm();
```

`useForm()` devuelve un objeto grande que incluye `formState`:

```js
formState = {
  errors: { ... },        // errores de validación
  isDirty: false,         // si se modificó algún campo
  isValid: true,          // si el formulario es válido
  isSubmitting: false,    // si se está enviando
  touchedFields: { ... }, // campos tocados
};
```

`formState: { errors }` significa: *«Del objeto `formState`, extraé solo `errors` y guardala en la variable `errors`»*. Equivale a:

```js
const formulario = useForm();
const errors = formulario.formState.errors;
```

---

## ✅ Resumen

| Concepto | Descripción | Hook / Librería |
|----------|-------------|-----------------|
| Input controlado | Valor manejado por el estado | `useState`, `value` + `onChange` |
| Varios campos | Agrupados en un objeto | `setForm(prev => ({ ...prev, ... }))` |
| Validación simple | Reglas en `handleSubmit` | JS + estado de errores |
| Validación profesional | Reglas por campo, sin `useState` | `react-hook-form` |
| Esquemas declarativos | Reglas centralizadas y reutilizables | `Yup` / `Zod` + `@hookform/resolvers` |
| Accesibilidad | Labels, `aria-invalid`, `role="alert"` | HTML + ARIA |

---

## ⚠️ Errores comunes

- Olvidar `e.preventDefault()` en `onSubmit` → recarga completa de la página.
- Inputs con `onChange` pero sin `value` → no controlados, el estado y la UI se desincronizan.
- `setForm({ ...form, ... })` en eventos rápidos → puede perder cambios; usá `setForm(prev => ...)`.
- Usar `register` **y** `value`/`onChange` manuales sobre el mismo input → se pisan entre sí.
- Con Yup, campos `type="number"` vacíos llegan como `""`: usá `.transform(...)` para convertirlos en `undefined` antes de validar.

---

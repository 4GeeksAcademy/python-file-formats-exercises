# `008` Falta el teléfono

En un JSON, un dato puede simplemente no estar. En este, algunos estudiantes no tienen la clave `phone` y el programa se detiene con un error: `KeyError: 'phone'`.

En un CSV eso no es posible: todas las filas tienen las mismas columnas, así que lo que falta es una **celda vacía**.

## 📝 Instrucciones:

1. Haz clic en **Run** y lee la última línea del error. ¿Con qué estudiante falla?

2. Cambia el programa para que las celdas sin datos queden vacías en `students.csv`. Puede faltar el teléfono o el curso. El nombre siempre está.

## 📎 Resultado esperado:

`students.csv`:

```text
name,course,phone
Ana,Python,555-0101
Luis,Python,
Eva,,555-0103
```

## 💡 Pista:

+ `student.get("phone", "")` te da un texto vacío si no hay teléfono.

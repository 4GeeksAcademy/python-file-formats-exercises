# `013` Sí y no

Un formulario guarda `yes` o `no` en un CSV, pero el JSON debe tener `true` o `false`, sin comillas.

Este programa usa `bool()` para convertir las respuestas y el resultado está mal: todo el mundo viene a cenar. `bool` no lee el texto. Solo comprueba si está vacío, así que `bool("no")` es `True`.

## 📝 Instrucciones:

1. Haz clic en **Run** y compara `answers.json` con `answers.csv`.

2. Corrige el programa: `yes` es `True` y `no` es `False`. Algunas personas lo escribieron en mayúsculas.

## 📎 Resultado esperado:

El principio de `answers.json`:

```json
[
  {
    "name": "Ana",
    "dinner": true
  },
  {
    "name": "Luis",
    "dinner": false
  },
```

## 💡 Pistas:

+ Una comparación con `==` ya te da `True` o `False`.

+ `"YES".lower()` te da `"yes"`.

+ Python escribe `True` y JSON escribe `true`. `json.dump` lo cambia por ti.

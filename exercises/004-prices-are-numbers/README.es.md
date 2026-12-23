# `004` Los precios son números

Todo lo que lees de un CSV es **texto**, incluso los números. Si lo guardas tal cual en un JSON, `"4.50"` mantiene sus comillas y otro programa no puede sumarlo.

## 📝 Instrucciones:

1. Haz clic en **Run** y abre `products.json`. Los precios y las unidades son textos.

2. Cambia el programa para que `price` sea un número con decimales y `units` un número entero. `name` sigue siendo un texto.

## 📎 Resultado esperado:

El principio de `products.json`:

```json
[
  {
    "name": "Olive oil",
    "price": 8.95,
    "units": 12
  },
```

## 💡 Pistas:

+ `float("4.50")` te da `4.5` e `int("12")` te da `12`.

+ Convierte los valores de cada fila antes de guardar la lista.

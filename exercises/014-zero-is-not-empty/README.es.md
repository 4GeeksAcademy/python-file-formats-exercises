# `014` Cero no es vacío

Tres tiendas envían sus datos. Una tiene **0** bicicletas. Otra no respondió, así que su celda está **vacía**. No es lo mismo: con 0 sabes que no queda ninguna y con una celda vacía no lo sabes.

El programa pierde esa diferencia. También tiene otro problema: convierte el código postal `08001` en el número `8001`. Un código postal parece un número, pero nunca lo sumas. Es un texto.

## 📝 Instrucciones:

1. Haz clic en **Run** y busca los dos problemas en `stores.json`.

2. Corrige el programa:
   - `postal_code` se queda como texto, con sus ceros al principio.
   - `bikes` es un número entero, y `0` sigue siendo `0`.
   - Si la celda está vacía, `bikes` es `None`, que en el JSON es `null`.

## 📎 Resultado esperado:

`stores.json`:

```json
[
  {
    "store": "Barcelona",
    "postal_code": "08001",
    "bikes": 0
  },
  {
    "store": "Madrid",
    "postal_code": "28004",
    "bikes": null
  },
  {
    "store": "Málaga",
    "postal_code": "29012",
    "bikes": 14
  }
]
```

## 💡 Pista:

+ En un `if`, el número `0` cuenta como `False`, pero el texto `"0"` cuenta como `True`. Comprueba el texto **antes** de convertirlo: `if row["bikes"] == "":`.

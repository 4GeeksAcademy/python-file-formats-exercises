# `005` Productos por código

Una tienda busca sus productos por código todo el día. Con una lista tiene que recorrerlos todos cada vez. Con un diccionario pide `products["K-02"]` y ya tiene la respuesta.

## 📝 Instrucciones:

1. Abre `products.csv` para ver los datos. Los códigos nunca se repiten.

2. Crea un diccionario donde cada clave sea un **código** y cada valor sea otro diccionario con el `name` y el `price` del producto. El precio es un número con decimales.

3. Guarda el diccionario en `products.json`.

## 📎 Resultado esperado:

El principio de `products.json`:

```json
{
  "K-01": {
    "name": "Frying pan",
    "price": 24.9
  },
```

## 💡 Pistas:

+ Empieza con un diccionario vacío y añade un producto en cada vuelta del bucle.

+ `json.dump` guarda los diccionarios igual que las listas.

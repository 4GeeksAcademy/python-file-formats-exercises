# `006` Pedidos con líneas

En un CSV todo tiene que caber en filas. Por eso un pedido con tres productos ocupa tres filas y el cliente se repite en todas:

```text
order,customer,product,quantity
A-10,Ana,Notebook,2
A-10,Ana,Pen,5
```

JSON puede tener listas dentro, así que cada pedido puede aparecer **una sola vez**, con sus productos dentro.

## 📝 Instrucciones:

1. Abre `order_lines.csv`. Las filas de un mismo pedido no siempre están juntas.

2. Crea una lista de pedidos. Cada pedido es un diccionario con `order`, `customer` y `lines`.

3. `lines` es una lista de diccionarios con `product` y `quantity`, que es un número entero.

4. Guarda la lista en `orders.json`. Los pedidos van en el orden en que aparecen por primera vez, y sus productos también.

## 📎 Resultado esperado:

El principio de `orders.json`:

```json
[
  {
    "order": "A-10",
    "customer": "Ana",
    "lines": [
      {
        "product": "Notebook",
        "quantity": 2
      },
```

## 💡 Pistas:

+ Usa un diccionario mientras agrupas: la clave es el número de pedido y el valor es el pedido completo.

+ Si el pedido todavía no está en el diccionario, añádelo con `"lines": []`. Después, añade siempre el producto con `append`.

+ `list(orders.values())` te da la lista que tienes que guardar.
